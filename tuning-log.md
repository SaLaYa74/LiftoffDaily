# Liftoff Daily tuning log

## 2026-11-01: page designed and first formats built (Claude, with the owner)
- Name: Liftoff Daily, @liftoff_daily (open on IG + TikTok). Plan in PLAYBOOK.md.
- Built: data feeds (liftoff/sources.py), check gate (liftoff/checks.py), photo Reel engine with original ambient music
  (liftoff/video.py, liftoff/music.py), formats: Look Up countdown, Launch Week, Aurora alert (liftoff/reels.py).
- All jobs are preview-only (live=False). Samples are in samples/.
- Next to build: Scale comparisons, Just In news, git repo + Jarvis hookup.

## 2026-11-02: renamed to Liftoff Daily, Wow format, profile picture
- Owner picked **Liftoff Daily, @liftoff_daily** (open on IG, TikTok, YouTube). Folder is now LiftoffDaily/, package liftoff/.
  Lookalike to watch: @liftoffdaily (no underscore) is a small aviation creator.
- New format **Wow** (Tue 12:00, Sat 10:00 PT): a telescope image plus 3 facts, from a hand-checked queue (liftoff/wow.py).
  Images come from NASA's library or ESA/Webb and ESA/Hubble (CC BY 4.0); the release page's title and credit are checked
  live. Queue: Cosmic Cliffs (NASA Webb), N159 (ESA/Webb picture of the month, Oct 2026).
  Caught during review: N159's "230 light-years" is the width of the *image*, not the cloud. Fixed the wording.
- Profile picture: brand/profile_pic.png (gold rocket on a night sky; readable at 76px).
- Calendar now has ~3-4 Reels/week plus event days. Still need Scale and Just In formats to reach 2 a day.

## 2026-11-02 (evening): live
- Owner approved the previews and went live. All 7 jobs are live=True; posting also needs the repo variable POSTING_ENABLED=true.
- First posts: Tue Nov 3 11:00 Geminids "6 weeks away", Tue 12:00 Wow Cosmic Cliffs, Sat Wow N159,
  Mon Nov 9 Launch Week + Leonids "1 week". Aurora whenever NOAA issues a G2+ watch.
- Baseline to beat: the other pages' ~100-140 reach per Reel and 0 shares. Watch: reach, shares per reach, watch time vs length.
- About 3 posts a week for now; the Scale and Just In formats are next, to reach 2 a day.

## 2026-11-05 (Thu, check-in)

**Numbers (first 4 days):** 2 followers. 2 Reels. Look Up "Geminids 6 weeks away": 108 reach, 142 views, **2 shares**
(~1.9% shares per reach, the first shares on any of the three pages), 5.6 s avg watch on a 12.6 s Reel.
Wow "Cosmic Cliffs": 46 reach, 1.4 s avg watch on 11.2 s: most viewers left in the first second or two.
No errors in the run log; aurora jobs correctly skipped (no G2+ watch).

**Changed:** nothing. One post per format is far too little to judge.

**Watch Monday Nov 9 (review + queue upkeep):** the Wow queue has only 1 unposted entry (N159, Sat Nov 7), so Tue
Nov 10 has nothing unless Monday adds at least 4 (rule: keep 4+). sky.py only goes to the Geminids (Dec 13): stock it
through early January (Ursids, Quadrantids, Moon events, two sources each). Compare Sat's Wow (N159) first-second hold
against Cosmic Cliffs; if Wow stays under ~2 s watch, rework its first frame toward the Look Up style.

## 2026-11-09 (Mon, Jarvis full review + queue upkeep)

**Numbers (first week):** 4 followers. 4 Reels. Look Up "Geminids 6 weeks away": 114 reach, **2 shares**, 2 comments,
5.9 s watch. Wow N159: 138 reach, 3.0 s. Wow Cosmic Cliffs: 49 reach, 2.4 s. Launch Week (this morning): 5 reach so
far, 1 save. Aurora correctly skipped all week (no G2+ watch). No errors.

**Changed:**
1. **Wow queue refilled (was empty: Tue Nov 10 would have skipped).** Four new ESA/Webb entries, every fact taken from
   the release text: Treasure Chest (potm2607a: ~70 young stars, biggest ~19x the Sun, carved by stars like Eta
   Carinae), "Gravity is copying these galaxies" (potm2609a: lensing cluster, 300x+ magnified clumps, a galaxy seen
   4+ times, twice in one cluster), OMC-2 "every stage of star birth" (potm2605a: 2.5 light-years across, 1,280 ly),
   Arp 263 "Where did its partner go?" (potm2608a). Hooks are punchier/curiosity-first because Wow holds only 2.4-3.0 s
   vs Look Up's 5.9 s. All four built, image titles and credits checked live, covers checked.
2. **Bug fix (liftoff/video.py):** very wide panoramas (OMC-2) crashed the build ("box offset can't be negative"): after
   the rounded resize the crop window was a fraction of a pixel bigger than the photo. The crop is now clamped.
3. **Sky queue:** added the Quadrantids (night of Jan 3, 2027). IMO 2027 calendar: max Jan 4 03:25 UT, ZHR 80; AMS:
   peak night Jan 3-4, ~25/hour under dark skies. The Reel says "around 25 an hour" (the number both support for a
   real sky). Moon from USNO at build time: 15%, rising ~5am. **Ursids skipped on purpose**: ZHR ~10, a ~90% Moon,
   and IMO vs AMS don't point to the same US night.

**Not built:** "Scale" format. The queues were the urgent gap, and one week of data is too thin to pick the next format.

**Watch Mon Nov 16 (first baseline review):** Leonids 1-week Reel (today 11am) and tonight's Reel on Nov 16. Do the new
Wow hooks hold past 3 s? Shares per reach: Look Up 1.8% vs Wow 0%. Decide on Scale vs Just In (wider-science preview).

## 2026-11-14 (Sat, Claude with the owner): more Look Up, less Wow

**Numbers (14 days):** Look Up 145 avg reach, 4 shares, 4.8 s watch (the winner); Wow 78 reach, 3.3 s; launch week 43.
8 followers.

**Changed:** Wow once a week (Saturday; Tuesday dropped). Look Up now handles full moons (kind="moon"): the Dec 23
supermoon is queued (1 week out on Dec 16, and the night itself). Every claim is computed and checked at build time:
full at 8:28 PM ET Dec 23 (USNO), 221,667 miles away (JPL Horizons), the closest full moon of 2026 (Horizons distance at
all 13 of 2026's full moons), rises around sunset (USNO: 4:33 PM rise, 5:02 PM sunset, central US), still 99% lit on
Christmas Eve (USNO). Photo: NASA/Bill Ingalls, Dec 2017 supermoon over Washington. Test builds: 22 checks, 0 blocking.

## 2026-11-16 (Mon, Jarvis full review: first baseline)

**Numbers (30 days, 9 Reels):** 8 followers. Look Up 150 avg reach, 4.5 shares avg, 4.8 s watch (Geminids 6-weeks: 183 reach,
9 shares). Wow 83 reach, 0 shares, 3.3 s. Launch Week 78 reach, 2.5 s. Look Up is still the winner, but n=2.

**Bug fixed (autopost.py): two Wow Reels posted Sat Nov 14.** The 10:30 run posted House of Mirrors. A queued run
(10:33) had checked out the repo as it was when it was triggered, so it didn't see that post: it rebuilt the same Reel
(Instagram rejected it, luckily) and wrote "error" over the "posted" record. The 10:45 run saw "error", retried, and
posted the next Wow (OMC-2). Fix, in all three pages' runners: (1) every CI run pulls the latest state first;
(2) right before publishing, re-check posted.json and today's run record, and stop as "duplicate" if it's already out;
(3) the run log is merged, never overwritten, and a "posted" record can't be downgraded. No check loosened.

**Wow queue refilled (1 left → 4):** Red Spider Nebula (potm2510a), M77 "core outshines the galaxy" (potm2604a),
MACS J0553 "two galaxy clusters crashed" (potm2606a), after Arp 263. Every fact copied from the ESA/Webb release text
(e.g. legs "each extend about 3 light-years"; black hole "eight million times as massive as our Sun"; "seen as it
was 4.4 billion years in the past"; arc = "three images of a single background galaxy"). Skipped potm2603a: it's two
discs side by side and a vertical crop would show one. All 4 built, 0 blocking, covers checked.
**Today's Leonids "tonight" Look Up (11am):** test-built, 0 blocking (Moon 43% lit, sets ~11pm, from USNO).

**Not changed:** Scale / Just In not built this week (the duplicate bug and empty queue came first; 9 posts is too
thin). Sky queue runs to Jan 3 (Geminids arc, Dec 23 supermoon, Quadrantids).

**Watch Thu Nov 19:** Leonids tonight Reel shares; no duplicate posts. Next Monday: build Scale (one new format).

## 2026-11-20 — Launch-day posts replace the weekly roundup (owner request)
- Weekly launch roundup averaged ~100 views; Starship Flight 15 (Nov 13) went by without its own post.
- New: one Reel per big launch (Starship, Artemis, crewed, New Glenn, Falcon Heavy, NASA science), morning of or the
  afternoon before an overnight launch. Firm time required; RocketLaunch.live must list it within 2 h of LL2.
- No SpaceX footage/photos (copyrighted). Our own night-sky art; NASA's photo for Artemis only.
- Launch outcome ("it landed!") posts need a second source for the result: Jarvis hand-verifies those (radar).

## 2026-11-23 (Mon, Jarvis full review)

**Numbers:** 9 followers. Only **2 Reels in 7 days** (Look Up Leonids tonight 120 reach / 2.7 s; Wow Arp 263 73 reach,
1 share). 30 days: Look Up 154 avg reach, 4.3 shares; Wow 83 reach, 3.2 s; launch week 82. The page is starved: there's
no sky countdown due until the Geminids 2-week stage on Nov 29.

**New format: Scale (`reel_scale`, Tue 12:00 PT, from tomorrow).** It's the PLAYBOOK's "mind-blown scale" pillar and the
planned next format. Same photo pipeline, credit check and caption checks as Wow, with a SCALE chip and its own
hand-checked queue (liftoff/scale.py). Every number agrees between NASA Science's fact pages and NASA Goddard's
planetary fact sheets; the checked values are written next to each entry.
- Sun: 1.3 million Earths fill it (NASA; fact sheet volume ratio 1,304,000); ~865,000 miles wide (fact sheet radius
  695,700 km = 864,600 mi, 109 Earths); 330,000+ times Earth's mass (fact sheet 332,900). Photo: SDO, Sept 10 2025
  (PIA26681), zoomed to crop SDO's timestamp.
- Pluto smaller than our Moon: 1,477 mi (NASA; fact sheet 2,376 km) vs the Moon's ~2,160 mi (NASA radius 1,080 mi;
  fact sheet 3,475 km); "about half the width of the United States"; dwarf planet since 2006 (IAU). Photo: New
  Horizons enhanced color (PIA19952); the caption says the colors are enhanced.
Skipped Jupiter: NASA's page says "1,000 Earths could fit inside" while the fact sheet's volume ratio is 1,321, so the
two sources don't agree in meaning. Will come back with the 11x-wider fact and a high-res NASA photo.
Test builds: 19 checks each, 0 blocking; covers checked.

**Wow queue +1 (3 → 4 unposted):** Markarian 178 (ESA/Hubble potw2549a): Wolf-Rayet stars "just before they collapse
into black holes or neutron stars", 13 million light-years, blue compact dwarf. Every line is from the release text.
Credit ESA/Hubble & NASA, F. Annibali, S. Hong. Test build 19 checks, 0 blocking.

**Fixed (insights.py):** network timeouts are retried.

**Watch Thu Nov 26:** first Scale Reel (Tue): shares per reach vs Look Up (4.3) and Wow (0.2). Shenzhou 24 launch_day_pm
(Tue 4pm). Next Monday: Scale needs 2+ more entries (Jupiter 11x wider, Earth vs Moon, Olympus Mons) if it beats Wow.

## 2026-11-24: roundtable (owner: "Apply all")

**Numbers (28 days):** 1,026 reach, 8 followers; 100-160 views a post. Liftoff hasn't used the formula that works on the
other pages (everyone finds their own state on one screen, on the day it matters).

**Added (56dc819):**
- `skymap` (9am PT, idles except on peak nights: Geminids Sun Dec 13, Quadrantids Sun Jan 3): every state colored by
  cloud cover over the viewing window at its 2020 Census center of population. NWS sky cover and MET Norway must BOTH
  say ≤30% to call a state clear, both ≥70% for clouded out; anything else is a toss-up. Blocks unless all 51 states
  load fresh forecasts and the two agree on 60%+ of states. If it posts, that day's 11am "tonight" countdown is skipped.
- `reel_aurora` now opens on a map of NOAA's own "as low as ..." line when a G2+ watch names lower-48 states.

**Deadline (owner agreed):** Thu Dec 17 review. Still flat after the Geminids map → big moments only (skymap, aurora,
launch day, Look Up); Scale and Wow retired.

## 2026-11-29: weekly review (owner: "the space page could use a little more frequent posting"; "Apply all")

**Numbers (7 days):** followers 8 → 11; 4 posts: Wow 98 and 126, Scale 39, Shenzhou launch day 14.

**Changed (6f388fc):** weekly launch race chart (`launch_race`, Tue 12:00) replaces Scale: every orbital launch this
year by who launched it (LL2, checked against Jonathan McDowell's GCAT log; first build: SpaceX 129 of 280).
**Parked:** "ISS over your state tonight" map. Needs the Skyfield library (installing it was blocked here) and uses
NASA's public ISS ephemeris (OEM) as the second source vs CelesTrak's TLE. Waiting on the owner.
**Deadline unchanged:** Dec 17 review after the Geminids map.

**Update Nov 29 (later):** owner installed Skyfield; the ISS map is live (82cef9e). `iss_map` checks daily at 12:30 PT,
posts on nights with a bright pass (40°+) over 12+ states, at most every 3 days. CelesTrak vs NASA ephemeris agreed
within 0.05° on the first build (limit 2°). Liftoff now runs ~6-7 posts a week.

## 2026-11-30: Monday review (queue upkeep only)

**Numbers (7 days):** followers 11 (8 a week ago); 3 posts: Wow 126 views / 114 reach, Scale 39, Shenzhou launch day 14.
Average watch 2.5-3.5 s. The ISS map went live Nov 29 and hasn't had a qualifying night yet.

**Changed:** nothing in the format mix (yesterday's review already swapped Scale for the launch race and added the ISS map;
judging them needs posts first). Wow queue was down to 3 unposted, so added `ngc1792-star-storm` (ESA/Hubble potw2548a,
Dec 1, 2025): every fact matches the release text (over 50 million light-years, Columba, starburst, H-alpha red = new
stars, neighbor NGC 1808 "believed" to stir it up). Test build: 8/8 checks pass, all frames fit (first hook overflowed and
was shortened to "This galaxy is a *star storm*").

**Sky queue:** stocked through Quadrantids (Jan 3) and the Dec 23 supermoon. No major shower until the Lyrids (April); the
Ursids (Dec 21-22) are minor and wash out near full moon, so not added. Mars opposition (Feb 2027) is the next candidate
once a planet kind exists. USNO is still down: if it's down on Dec 14, move the supermoon countdown to the Skyfield/Horizons
fallback (radar note).

**Watch:** first launch_race (Tue Dec 1), first ISS map, Wow Sat Dec 5 (m77-beacon). Dec 17 keep-or-cut review unchanged.

## 2026-12-07 (Mon, Jarvis review: queue upkeep)

**Numbers (7 days):** followers 12 (11 a week ago). Look Up 119 views / 2 saves / 2 shares (Sun) and 136; launch race
158 / 5.3 s watch; ISS map 116; Wow 52 (6.4 s watch). Every post still sits at the ~100 test audience.
**Health:** USNO is back up (HTTP 200), so the Dec 23 supermoon countdown has its primary source again.
**Changed:** Wow queue was at 3 unposted (rule: 4). Added `ngc4394-milky-way-twin` (ESA/Hubble potm2611a, Nov 24,
2026): "Our galaxy may look like this". Every fact matches the release text (about 55 million light-years, Coma
Berenices, one of 1,000+ Virgo Cluster galaxies, closely resembles a face-on Milky Way, ~65% of nearby spirals have
a bar, bars may be temporary). Test build: 19/19 checks pass; frames fit with no overflow.
**Sky queue:** stocked through the Quadrantids (Jan 3) and the Dec 23 supermoon; nothing major again until April.
**Watch:** Geminids map Sun Dec 13. Keep-or-cut review Thu Dec 17 stays as agreed.

## 2026-12-14 (Mon, Jarvis weekly review: queue upkeep + a bug fix)

**Numbers:** followers **13** (12 a week ago). 7 days: launch race 141 views, Geminids sky map 137 (1 day old), Look Up
135 / 2 shares, Wow 126 and 36. 30 days: every format averages 82-122 reach, 2-5 s watch. Still the ~100 test audience.
**Health:** no errors or blocks; daily skips are expected (no storm watch, no big launch, no bright ISS pass).

**Fixed (sources.py):** ESA/Webb and ESA/Hubble reuse picture ids (both have a "potm2611a"), and esa_image cached the
download under the bare file name. A test build of Webb's Dec 3 Carina picture came out with Hubble's NGC 4394 galaxy
(cached Dec 7) under a Carina caption. Cache names now carry the site (esawebb_/esahubble_). Checked: no posted Wow
used a colliding id.
**Queue:** Wow was at 3 unposted (rule: 4). Webb's Carina picture was dropped (its only large file is 383 megapixels,
too big to render). Added `m30-wrong-way-cluster` (ESA/Hubble potm2610a, Nov 5, 2026): 27,500 light-years, Capricornus,
globular clusters 11.5-13.5 billion years old (said as "clusters like it"), M30 orbits against the galaxy's spin so it
"may" have been captured. Test build: 0 blocking; frames fit, image is M30. Sky queue unchanged (supermoon Dec 23,
Quadrantids Jan 3; nothing major until April).

**Watch Thu Dec 17:** the agreed keep-or-cut review. The Geminids map is at 137 views after a day and followers are flat,
so the cut (keep skymap, aurora, launch_day, lookup; retire scale_tue and wow_sat) is likely.

## 2026-12-17 (Thu, Jarvis check-in: the Dec 17 keep-or-cut review)

**Numbers:** followers **13** (13 on Mon, 8 on Nov 23). 4 days: launch race 135 views / 106 reach / 5.5 s watch, Look Up
118 / 104 / 1 share. 30 days, every format still sits at the ~100 test audience: launch race 145 avg views (3 posts),
Geminids sky map 138 (the test post), Look Up 137 (4 posts, ~1.2 shares each, the only format with shares), ISS map 116,
Wow 90 (5 posts), Scale 43. Account reach 258 in 28 days.
**Health:** no errors or blocks. Skips are expected: no G2+ storm watch, no big launch, no evening ISS pass over 12+
states since Nov 30 (Dec 16's ISS check ran at 3pm instead of 12:30, after the 3pm cutoff; the Mac was likely asleep).

**Changed (the rule the owner approved Nov 24):** the Geminids map stayed far under ~1,000 views and followers didn't
jump, so Liftoff is cut to big moments only. In schedule.py, `launch_race` (it took Scale's Tuesday slot on Nov 29) and
`wow_sat` are commented out with a dated note; builders and the Wow queue are kept. Still live: skymap, lookup,
aurora_am/pm/eve, iss_map, launch_day_am/pm (all idle unless something is due). `autopost.py --list` shows those 8.
Expect ~1-3 posts a week now (Dec 23 supermoon countdown, Quadrantids map Jan 3, aurora/launch/ISS when they happen).

**Watch:** Dec 23 supermoon + Quadrantids map (Jan 3). Wow queue upkeep is no longer needed while wow_sat is off;
sky queue still needs stocking ~8 weeks ahead (next major shower: Lyrids, April).

## 2026-12-21 (Mon, Jarvis weekly review: no changes)

**Numbers:** followers **13** (flat). 7 days: launch race 136 views, Look Up 120 / 1 share, Starship launch day (Sat) 72 / 2 shares /
2 comments, today's "new date" Reel 12 after an hour. Still the ~100 test audience.
**Health:** no errors or blocks. Supermoon "tonight" Reel test-built for Wed Dec 23: 22 checks, 0 blocking; USNO is up.
**Not changed:** big-moments-only started Dec 17. Sky queue: supermoon Dec 23, Quadrantids Jan 3; nothing major until April.
**Watch:** Starship catch Reels (today / Tue), supermoon Wed. Delete starship_catch 60 hours after liftoff.

## 2026-12-29 (Tue; Monday's Jarvis weekly review, run a day late: no changes)

**Numbers:** followers **13** (flat for two weeks). 7 days: supermoon "tonight" (Wed) 148 views, Quadrantids countdown (Sun) 151, 1 save and 1 share
each. Account reach 244. Still the ~100 test audience.
**Health:** no errors or blocks. The radar retired the finished Starship job; the ship catch never got its second source, so it wasn't posted.
**Not changed:** big-moments-only since Dec 17. Wow upkeep stays off while wow_sat is off.
**Watch:** Quadrantids map Sun Jan 3. On Dec 29 its two forecasts agreed on only 28 states, which blocks the post; they usually get closer nearer the
night. Nothing is queued in sky.py after Jan 3: Mars at its closest (Feb 2027) needs a new "planet" kind, worth deciding on at a January review.

## 2026-12-31 (Thu, Jarvis check-in: no changes to posts)

**Numbers:** followers **13** (flat). One post in 4 days: the Quadrantids countdown (Sun), 154 views / 125 reach / 1 save / 1 share / 3.9 s watch.
**Health:** no errors or blocks. Skips are expected: no storm watch, no big launch, no bright ISS pass.
**Fixed (render.py, all three repos):** every frame fetched its fonts from Google again, and a SharpCharts test build came out in Arial and Times
with nothing noticing. Fonts are now downloaded once per run and built into the page; if they can't load, the build stops and the next run tries again.
**Tooling:** insights.py asks for six numbers at once instead of one, so reports take seconds.
**Watch:** Quadrantids map Sun Jan 3. The two forecasts agreed on only 29 states on last night's radar check, which blocks the post; they get re-read that
morning. After Jan 3 sky.py has nothing queued, so Monday's review should decide on a "planet" kind for Mars (Feb 2027).
