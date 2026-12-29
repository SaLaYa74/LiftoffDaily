"""Liftoff Daily posting calendar (US Pacific). Edit freely; no workflow change needed.
live=False means PREVIEW (built + checked, not published). Owner approved going live on 2026-11-02."""
from dataclasses import dataclass

WINDOW_HOURS = 12
MAX_POSTS_PER_DAY = 3
MON, TUE, WED, THU, FRI, SAT, SUN = range(7)
EVERY_DAY = (MON, TUE, WED, THU, FRI, SAT, SUN)


@dataclass(frozen=True)
class Job:
    name: str
    builder: str
    days: tuple
    time: str
    live: bool = False
    note: str = ""
    trial: bool = False


JOBS = [
    # Moments, not the calendar: each of these checks every day and idles unless something is due.
    # Sky-event countdowns (6 weeks / 2 weeks / 1 week / tomorrow / tonight). 11am PT = 2pm ET: early enough to plan the night.
    # Nov 24 roundtable (owner: "Apply all"): on a big shower's peak night, a find-your-state cloud map at 9am PT
    # (NWS + MET Norway must agree). It replaces that day's "tonight" countdown; idles every other day.
    Job("skymap",      "reel_sky_map",     EVERY_DAY, "09:00", live=True, note="Reel: peak-night cloud map, every state (Geminids, Quadrantids)"),
    Job("lookup",      "reel_lookup",      EVERY_DAY, "11:00", live=True, note="Reel: sky-event countdown (meteor showers, supermoons)"),
    # Aurora: NOAA issues storm watches at any hour, so three chances a day; one post per night at most.
    Job("aurora_am",   "reel_aurora",      EVERY_DAY, "08:00", live=True, note="Reel: northern lights alert (NOAA G2+ watch)"),
    Job("aurora_pm",   "reel_aurora",      EVERY_DAY, "13:00", live=True, note="Reel: northern lights alert (NOAA G2+ watch)"),
    Job("aurora_eve",  "reel_aurora",      EVERY_DAY, "16:30", live=True, note="Reel: northern lights alert (NOAA G2+ watch)"),
    # Weekly
    # Nov 14: Wow drops to once a week (78 reach, ~3 s watch vs Look Up's 145 reach and shares); Saturday kept.
    # Nov 23 (Jarvis): Liftoff posted only 2 Reels in the last 7 days (sky calendar gap until Nov 29), so the planned
    # "Scale" format starts Tuesday noon. Same photo pipeline and hand-checked queue rules as Wow.
    # Nov 29 roundtable (owner: "the space page could use a little more frequent posting"; "Apply all"): Scale (39 views)
    # gives Tuesday to the weekly launch race chart (LL2, checked vs McDowell's GCAT log).
    # Nov 29: space station over your state tonight (CelesTrak + NASA ephemeris must agree). Checks daily, posts only on
    # nights with a bright pass over 12+ states, at most every 3 days (~2 a week).
    Job("iss_map",     "reel_iss",         EVERY_DAY, "12:30", live=True, note="Reel: space station over your state tonight (map with local times)"),
    # Dec 17 (Jarvis, the keep-or-cut rule the owner approved Nov 24): the Geminids map got 138 views (rule: ~1,000)
    # and followers stayed flat (13), so Liftoff drops to big moments only. The two weekly calendar formats are
    # retired: launch_race (took Scale's Tuesday slot; 3 posts, 145 avg views, 0 shares) and wow_sat (5 posts, 90 avg
    # views). Builders kept. Event-driven jobs stay: skymap, lookup, aurora_*, iss_map, launch_day_*.
    # Job("launch_race", "reel_launch_race", (TUE,), "12:00", live=True, note="Reel: launch race, every orbital launch this year by who launched it"),
    # Job("wow_sat",     "reel_wow",         (SAT,), "10:00", live=True, note="Reel: telescope image + 3 facts (hand-checked queue in liftoff/wow.py)"),
    # Nov 20 (owner): the weekly launch roundup (~100 views) is retired for posts on the day of big launches
    # (Starship, Artemis, crewed, New Glenn, Falcon Heavy, NASA science). Morning check for today; afternoon check
    # catches overnight and early-morning launches. Idles on days with nothing big.
    Job("launch_day_am", "reel_launch_day", EVERY_DAY, "07:00", live=True, note="Reel: big launch today (LL2 + RocketLaunch.live)"),
    Job("launch_day_mid", "reel_launch_day", EVERY_DAY, "08:30", live=True, note="Reel: launch that firmed up or moved to today after 7am"),
    Job("launch_day_pm", "reel_launch_day", EVERY_DAY, "16:00", live=True, note="Reel: big launch tonight / early tomorrow"),
    # Dec 20 (Jarvis): Starship Flight 16 tries to catch the booster (launch day) and the ship (~22 hours later). Posts
    # each catch only once LL2 and a second source confirm it; posts nothing for any other result. If the launch slips,
    # it follows LL2's new date. Idle 60 hours after liftoff: delete then.
    # RETIRED Dec 29 (Jarvis): booster catch posted Dec 21; the ship catch never got its second source inside the window.
    # Job("starship_catch", "reel_starship_catch", EVERY_DAY, "11:00", live=True, note="Reel: Starship Flight 16 booster / ship caught (confirmed)"),
]
