"""Space station over your state tonight (Nov 29 roundtable, owner: "the space page could use a little more frequent
posting"; "Apply all").

For each state's 2020 Census center of population, the brightest visible pass of the International Space Station
tonight: the station must be in sunlight while the observer is in darkness (Sun below -6 degrees), at least 10 degrees
up. "Bright" = it climbs 40 degrees or higher.

Two independent orbit sources must agree, or nothing posts:
  - CelesTrak's current orbital elements (TLE, from U.S. Space Force tracking), propagated with SGP4 (Skyfield)
  - NASA's own published ISS ephemeris (Johnson Space Center trajectory operations, OEM state vectors every 4 minutes)
At every state's best pass, the station's height in the sky from NASA's file must match the TLE's within 2 degrees.
Our own sky-math is also self-checked against Skyfield's built-in calculation.
"""
import math
import os
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

from . import skymap as M
from . import sources as S
from .core import DataError

TLE_URL = "https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE"
OEM_URL = "https://nasa-public-data.s3.amazonaws.com/iss-coords/current/ISS_OEM/ISS.OEM_J2K_EPH.txt"
MIN_ALT, BRIGHT = 10.0, 40.0


def _sky():
    from skyfield.api import Loader
    ld = Loader(os.path.join(S.CACHE, "skyfield"))
    return ld.timescale(), ld("de421.bsp")          # JPL planetary ephemeris (downloaded once from NASA JPL / NAIF)


def tle(rep):
    lines = [l.strip() for l in S._fetch(TLE_URL, ttl_min=360, raw=True).decode().strip().splitlines()]
    ok = len(lines) >= 3 and lines[0].startswith("ISS") and lines[1].startswith("1 25544") and lines[2].startswith("2 25544")
    if not rep.require(ok, "iss: CelesTrak elements for the ISS (25544)", f"{lines[:3]}"):
        raise DataError("CelesTrak TLE didn't parse")
    return lines[1], lines[2]


def oem(rep, t_end):
    txt = S._fetch(OEM_URL, ttl_min=360, raw=True).decode("utf-8", "replace")
    rows, stop = [], None
    for line in txt.splitlines():
        c = line.split()
        if line.startswith("USEABLE_STOP_TIME"):
            stop = datetime.fromisoformat(line.split("=")[1].strip()).replace(tzinfo=timezone.utc)
        if len(c) == 7 and c[0][:2] == "20" and "T" in c[0]:
            try:
                t = datetime.fromisoformat(c[0]).replace(tzinfo=timezone.utc)
                rows.append((t, [float(x) for x in c[1:4]], [float(x) for x in c[4:7]]))
            except ValueError:
                continue
    rep.require(len(rows) > 1000 and "EME2000" in txt, "iss: NASA ephemeris loaded (EME2000)", f"{len(rows)} vectors")
    rep.require(bool(stop) and stop >= t_end, "iss: NASA ephemeris covers tonight", f"usable until {stop}")
    return rows


def _hermite(rows, t):
    """NASA position (km, EME2000) at t: cubic Hermite between the two 4-minute vectors around it."""
    lo, hi = 0, len(rows) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if rows[mid][0] <= t:
            lo = mid
        else:
            hi = mid
    (t0, p0, v0), (t1, p1, v1) = rows[lo], rows[hi]
    h = (t1 - t0).total_seconds()
    s = (t - t0).total_seconds() / h
    a, b, c, d = 2 * s ** 3 - 3 * s ** 2 + 1, s ** 3 - 2 * s ** 2 + s, -2 * s ** 3 + 3 * s ** 2, s ** 3 - s ** 2
    return [a * p0[i] + b * h * v0[i] + c * p1[i] + d * h * v1[i] for i in range(3)]


def _alt(ts, t, r_km, lat, lon):
    """Height above the horizon (degrees) of an Earth-centered inertial position, seen from lat/lon at sea level."""
    from skyfield.api import wgs84
    from skyfield.framelib import itrs
    R = itrs.rotation_at(t)
    r = [sum(R[i][j] * r_km[j] for j in range(3)) for i in range(3)]
    o = wgs84.latlon(lat, lon).itrs_xyz.km
    d = [r[i] - o[i] for i in range(3)]
    la, lo = math.radians(lat), math.radians(lon)
    up = (math.cos(la) * math.cos(lo), math.cos(la) * math.sin(lo), math.sin(la))
    return math.degrees(math.asin(sum(d[i] * up[i] for i in range(3)) / math.sqrt(sum(x * x for x in d))))


def _tz(lat, lon):
    return S._fetch(f"https://api.weather.gov/points/{lat:.4f},{lon:.4f}", 30 * 24 * 60)["properties"]["timeZone"]


def tonight(rep, now=None):
    """{fips: dict(abbr, name, tz, peak (deg) or None, when (utc) or None, kind 'bright'|'low'|'none')}, window (t0, t1)."""
    from skyfield.api import EarthSatellite, wgs84
    now = now or datetime.now(timezone.utc)
    t0 = now.replace(hour=20, minute=0, second=0, microsecond=0)        # noon PT ...
    if t0 < now - timedelta(hours=2):
        t0 += timedelta(days=1)
    t1 = t0 + timedelta(hours=14)                                        # ... to 2am PT / 5am ET
    ts, eph = _sky()
    l1, l2 = tle(rep)
    sat = EarthSatellite(l1, l2, "ISS", ts)
    age = abs((ts.from_datetime(now) - sat.epoch))
    rep.require(age < 3, "iss: TLE is fresh (under 3 days old)", f"{age:.1f} days")
    nasa = oem(rep, t1)
    earth, sun = eph["earth"], eph["sun"]
    out, worst, selfcheck = {}, 0.0, 0.0
    for f, c in M.centers().items():
        obs = wgs84.latlon(c["lat"], c["lon"])
        times, events = sat.find_events(obs, ts.from_datetime(t0), ts.from_datetime(t1), altitude_degrees=MIN_ALT)
        best = None
        for t, e in zip(times, events):
            if e != 1:                                                  # culmination only
                continue
            alt = (sat - obs).at(t).altaz()[0].degrees
            if not sat.at(t).is_sunlit(eph):
                continue
            if (earth + obs).at(t).observe(sun).apparent().altaz()[0].degrees > -6:
                continue
            if best is None or alt > best[0]:
                best = (alt, t)
        rec = {**c, "tz": _tz(c["lat"], c["lon"]), "peak": None, "when": None, "kind": "none"}
        if best:
            alt, t = best
            # self-check: our own sky-math on the TLE position equals Skyfield's
            selfcheck = max(selfcheck, abs(_alt(ts, t, sat.at(t).position.km, c["lat"], c["lon"]) - alt))
            # second source: NASA's ephemeris at the same moment
            na = _alt(ts, t, _hermite(nasa, t.utc_datetime()), c["lat"], c["lon"])
            worst = max(worst, abs(na - alt))
            rep.require(abs(na - alt) <= 2.0, f"iss: {c['abbr']} pass height agrees (CelesTrak vs NASA)",
                        f"TLE {alt:.1f} vs NASA {na:.1f} degrees")
            rec.update(peak=alt, when=t.utc_datetime(), kind="bright" if alt >= BRIGHT else "low")
        out[f] = rec
    rep.require(selfcheck < 0.05, "iss: our sky-math matches Skyfield's", f"off by {selfcheck:.3f} degrees")
    rep.require(len(out) == 51, "iss: all 50 states + DC computed", f"{len(out)}")
    rep.add("pass", f"iss: largest CelesTrak vs NASA difference {worst:.2f} degrees")
    return out, (t0, t1)


def local_time(rec):
    t = rec["when"].astimezone(ZoneInfo(rec["tz"]))
    return f"{t:%-I:%M}{'a' if t.hour < 12 else 'p'}"
