"""Starship catch results (Dec 20, 2026, Jarvis): "SpaceX just caught the booster" / "both halves are back".

Posts only a CONFIRMED CATCH, never a guess: Launch Library 2 must mark the landing a success at Starbase, and SpaceX's
own flight recap or a named outlet's headline must say the same. Anything else (diverted, lost, unclear, sources
disagree) posts nothing here; the morning radar writes those up by hand.
"""
import os
import re
import urllib.parse
from datetime import datetime, timedelta, timezone

from . import checks as C
from . import look as K
from . import sources as S
from .core import DataError, NoContent
from .video import Beat, photo_reel

FLIGHT = 16
LL2_ID = "82873f6f-dc68-46bd-a3cb-456a3871ed27"
OUTLETS = ("SpaceNews", "Arstechnica", "Spaceflight Now", "NASASpaceflight", "SpacePolicyOnline.com", "Space.com",
           "CNBC", "Reuters", "NASA", "CNN")
# A headline with any of these isn't reporting a finished catch.
NOT_A_RESULT = re.compile(r"\b(will|would|could|may|might|if|to catch|attempts?|attempting|aims?|plans?|set|sets|ahead|"
                          r"before|possible|potential|try|tries|tried|how|why|watch|live|fails?|failed|miss(es|ed)?|not|"
                          r"no|without|abort(s|ed)?|divert(s|ed)?|skips?|explo\w+|loses?|lost|crash\w*|almost|nearly|"
                          r"next|eyes|targets?|preview)\b|\?|n't", re.I)
CATCH = re.compile(r"\b(catches|caught|catch)\b", re.I)
BOOSTER = re.compile(r"\b(booster|super heavy)\b", re.I)
BOTH = re.compile(r"\b(both|fully|full recovery|entire|whole)\b", re.I)


def headline_says(title, stage):
    """True only for a plain statement that the catch happened: 'SpaceX catches Super Heavy booster'."""
    if NOT_A_RESULT.search(title) or not re.search(r"spacex|starship|super heavy", title, re.I):
        return False
    if stage == "booster":
        return bool(CATCH.search(title) and BOOSTER.search(title))
    return bool(BOTH.search(title) and (CATCH.search(title) or re.search(r"\brecover(s|ed|y)\b", title, re.I)))


def recap_says(paragraphs, stage):
    """SpaceX's flight page after the flight: past-tense liftoff, then the catch, sentence by sentence."""
    text = [re.sub(r"<[^>]+>", "", p) for p in paragraphs]
    if not any(re.search(r"\blifted off\b", p) for p in text):
        return False                                   # still the pre-launch page ("will attempt to catch...")
    sentences = [s for p in text for s in re.split(r"(?<=[.!?])\s+", p)]
    done = [s for s in sentences if re.search(r"\b(caught|to catch|successful catch|catching)\b", s)
            and not re.search(r"\b(will|would|if|earlier|previous(ly)?|prior|attempt\w*|abort\w*|divert\w*|not|planned|"
                              r"future|unsuccessful\w*|Flight (5|7|8|15))\b", s, re.I)]
    booster = any(BOOSTER.search(s) for s in done)
    ship = any(re.search(r"\b(Starship|ship|upper stage|both)\b", s) and not BOOSTER.search(s)
               or re.search(r"\bboth\b", s) for s in done)
    return booster if stage == "booster" else booster and ship


def _landing(stages):
    """(success flag, at Starbase?) for a stage in LL2's detailed launch."""
    l = ((stages or [{}])[0] or {}).get("landing") or {}
    site = ((l.get("landing_location") or {}).get("location") or {}).get("name") or ""
    return l.get("success"), "Starbase" in site, l.get("description") or ""


def _state(now):
    d = S._fetch(f"https://ll.thespacedevs.com/2.3.0/launches/{LL2_ID}/", ttl_min=8)
    r = d.get("rocket") or {}
    return {"name": d["name"], "net": S._utc(d["net"]), "status": (d.get("status") or {}).get("abbrev") or "?",
            "booster": _landing(r.get("launcher_stage")), "ship": _landing(r.get("spacecraft_stage"))}


def _second_source(stage, since):
    """Names of the sources, other than LL2, that say the catch happened."""
    found = []
    try:
        d = S._fetch(f"https://content.spacex.com/api/spacex-website/missions/starship-flight-{FLIGHT}", ttl_min=8)
        if recap_says([p.get("content") or "" for p in d.get("paragraphs") or []], stage):
            found.append("SpaceX")
    except (OSError, ValueError):
        pass                                           # one source down: the other can still confirm
    q = urllib.parse.urlencode({"limit": 40, "search": "SpaceX", "ordering": "-published_at",
                                "published_at_gte": f"{since:%Y-%m-%dT%H:%M:%SZ}"})
    try:
        for a in S._fetch(f"https://api.spaceflightnewsapi.net/v4/articles/?{q}", ttl_min=8)["results"]:
            if a["news_site"] in OUTLETS and S._utc(a["published_at"]) >= since and headline_says(a["title"], stage):
                found.append({"Arstechnica": "Ars Technica"}.get(a["news_site"], a["news_site"]))
    except (OSError, ValueError, KeyError):
        pass
    return list(dict.fromkeys(found))


def reel_starship_catch(out_dir, posted=None, now=None):
    from .reels import _post, _sky_bg
    posted = posted or {}
    now = now or datetime.now(timezone.utc)
    keys = {s: f"starship-{FLIGHT}-{s}" for s in ("booster", "both")}
    if keys["both"] in posted:
        raise NoContent(f"Flight {FLIGHT}'s result is already posted.")
    st = _state(now)
    age = now - st["net"]
    if age < timedelta(hours=-12) or age > timedelta(hours=60):
        raise NoContent(f"Starship Flight {FLIGHT} isn't flying today.")
    if age < timedelta(minutes=7) or st["status"] in ("Go", "TBC", "TBD", "Hold"):
        raise DataError("Not launched yet.")
    (b_ok, b_home, b_note), (s_ok, s_home, _) = st["booster"], st["ship"]
    if b_ok is False or (b_ok and not b_home):
        raise NoContent("The booster wasn't caught; this job only posts catches.")
    if not b_ok:
        raise DataError("Launch Library 2 hasn't recorded the booster's landing yet.")
    if s_ok is False or (s_ok and not s_home):
        raise NoContent("The ship wasn't caught; this job only posts catches.")     # "Next: catch the ship" would be false
    stage = "both" if s_ok and s_home else "booster"
    if stage == "booster" and (keys["booster"] in posted or age > timedelta(hours=20)):
        raise DataError("Waiting for the ship's landing.")
    # The "both" headline must come from after the ship is back (about 22 hours up), not from launch-day stories.
    if stage == "both" and age < timedelta(hours=20):
        raise DataError("The ship is down far earlier than planned; not posting without a person looking.")
    confirmed = _second_source(stage, st["net"] + (timedelta(hours=20) if stage == "both" else timedelta(minutes=6)))
    if not confirmed:
        raise DataError(f"LL2 says the {stage} catch worked; waiting for a second source.")

    rep = C.Report(f"starship {stage} catch")
    rep.require(st["name"].endswith(f"(Starship Flight {FLIGHT})"), "flight: LL2 entry is the right flight", st["name"])
    rep.require("Failure" not in st["status"], "flight: LL2 doesn't call the launch a failure", st["status"])
    rep.require(b_ok is True and b_home, "booster: LL2 says landed at Starbase", b_note)
    rep.require(stage == "booster" or (s_ok is True and s_home), "ship: LL2 says landed at Starbase", str(st["ship"]))
    rep.require(bool(confirmed), "catch: confirmed by a second source", "none")
    lay, name = "low", f"Starship Flight {FLIGHT}"
    if stage == "booster":
        # History: SpaceX's own recaps call Flight 8's the third booster catch; Flights 9-15 had none.
        beats = [
            Beat(K.hook("SpaceX just caught the *booster*", name, chip="CONFIRMED", layout=lay), 2.4),
            Beat(K.line("Only the *4th ever*", sub="The last booster catch was Flight 8, in March 2025", layout=lay), 2.6),
            Beat(K.line("Next: *catch the ship*", sub="Both would be a first for any orbital rocket", chip="STILL UP THERE",
                        layout=lay), 2.8),
            Beat(K.send("Will they catch *both*?", "Yes or no? Comment your call 👇", layout=lay), 2.2),
        ]
        head = f"🚀 SpaceX just caught {name}'s booster out of the air with the launch tower's arms."
        body = ["It's the 4th Super Heavy booster ever caught, and the first since Flight 8 in March 2025.", "",
                "Now the ship. SpaceX plans to bring it back to the same tower after about 22 hours in orbit. Catching both "
                "would be the first full recovery of an orbital rocket.", "",
                "Will they catch both? Yes or no 👇"]
    else:
        beats = [
            Beat(K.hook("They caught *both halves*", name, chip="CONFIRMED", layout=lay), 2.4),
            Beat(K.line("A *first* for any orbital rocket", sub="Booster and ship, both back at the launch site", layout=lay), 2.8),
            Beat(K.line("The goal: *fly it again*", sub="Catch it, refuel it, relaunch it", layout=lay), 2.4),
            Beat(K.send("Would *you* ride it?", "Yes or no? Comment your call 👇", layout=lay), 2.2),
        ]
        head = f"🚀 SpaceX caught both halves of {name}: first the booster, then the ship about a day later."
        body = ["SpaceX said before launch that catching both would be the first full recovery of an orbital launch system.", "",
                "Would you ride it? Yes or no 👇"]
    key = keys[stage]
    os.makedirs(out_dir, exist_ok=True)
    bg = _sky_bg(os.path.join(out_dir, "sky.jpg"), key)
    mp4, cover = photo_reel(out_dir, key, bg, "", beats, seed=key, focus=((0.5, 0.45), (0.5, 0.4)), zoom=(1.0, 1.12), layout=lay)
    caption = "\n".join([head, "", *body, "", "📤 Send this to your launch buddy. 🔔 Follow for launch-day alerts.", "",
                         f"Source: The Space Devs Launch Library 2, confirmed by {' and '.join(confirmed[:2])}.",
                         "Graphic: Liftoff Daily (our own night-sky art).", "#starship #spacex #space #rocket"])
    return _post(key, mp4, cover, caption, rep)
