# Instagram trial reels strategy (`loganfit.mike`)

Started 2026-11-28. This file holds the rules. `trials.csv` holds every test and its result.
`batches/` holds each week's kit for Mike. The weekly Buffer refill runs the loop below every Sunday.

## What trial reels are

A trial reel is shown to **non-followers only**. It doesn't appear on the grid or to followers
unless it is shared to them. That makes it a free A/B test on cold audiences: the Reel
can flop and the account takes no hit. Requirements: a public Business/Creator account with 200+
followers. Mike confirmed the Trial switch is available (2026-11-28).

**How trials get posted:** Mike uploads them in the Instagram app (Trial: on). Buffer's API supports
trial reels (`trialReelGraduationStrategy`). The Buffer tool Claude uses doesn't expose that field,
and a test draft confirmed it isn't saved. So trials don't go through Buffer and don't use any of
the 10 Buffer slots.

**Update 2026-12-24 — why no trial has ever posted, and the fix.** Mike confirmed he wasn't sure how trials work and
doesn't think any went out. They didn't: the weekly kits relied on him posting each one by hand in the app, and that never
happened, which is why four weeks produced zero data. What's true now:
- **Eligibility:** public professional (business or creator) account with 200+ followers, eligible for recommendations
  (Settings > Account Status). `loganfit.mike` is a business account (Buffer: "Instagram Professional Account").
- **Buffer can now schedule trials.** The create_post tool exposes `metadata.instagram.trialReelGraduationStrategy`
  (`manual` = stays a trial until Mike shares it; `automatic` = Instagram shares it with followers if it performs).
  Requirements: Reel, automatic scheduling, no collaborators. Publishing fails if the account is under the follower minimum.
  Use `manual` only, so trials never reach followers (this file's graduation rule).
- **Cost:** each trial uses one of Instagram's 10 free-plan Buffer slots while it waits.
- **Where to check:** Profile > Reels > "Trial reels" card; tap one > View insights (views, likes, comments, shares,
  watch time). Insights appear within about 24 hours. Trials don't appear on the grid.
- **Status:** Mike approved on 2026-12-24. T09A (6b2c886119ced2050a8970e3) and T09B (6b2c8868b187c1e57c936e79) are
  scheduled in Buffer as `manual` trials; Buffer confirmed the setting. T10A/T10B go in as slots free (Dec 25, Dec 27).
  From now on the refill schedules each week's 4 trials itself (7:00 PM ET, `manual`), and they come back through Buffer metrics
  for scoring, so no screenshots are needed.

**Graduation: leave trials in trial. Never press "Share to followers".** A winner comes back later
as a fresh main-feed Reel through Buffer. The trial keeps finding non-followers, and followers get
a new post instead of a reshare. Several 2026 practitioner guides recommend this (Marberry, Mindwand).

## What the data says (23 Buffer Reels, Oct 7 to Nov 25)

Snapshot: `data/ig-posts-2026-11-28.json`. Scoreboard: `python3 scripts/ig_metrics.py <dump> content/reels/trials/trials.csv`.

| Format | Reels | Median views | Best |
|---|---|---|---|
| Coach's Correction (boxing/form fix, pain-point hook) | 8 | ~1,800 | 3,295 (curls), 3,286 (jab), 2,855 (get hit), 2,142 (punch harder) |
| Sunday Reset (mobility) | 5 | ~890 | 1,340 |
| 20-Minute Fix (workout) | 8 | ~650 | 1,014 |
| On the Pads (class footage) | 1 | 527 | 527 |

- **The format that works is a fix with a pain-point hook:** "If your arms aren't growing, watch how
  you curl." "After 15 years of coaching boxing, this is the mistake I fix most." Workout and mobility
  Reels get half the views or less.
- **Reach is falling.** October median ~1,340 views; November ~630. The same follower base sees every
  post, so growth has to come from non-followers. That is the job trials do.
- **Viewers leave early.** Median watch time is 4.7s on 10–25s clips. Every finished Reel opens on a
  2.2-second dimmed title card before any movement. The jab Reel (11.6s average watch) kept people longest.
- **Saves and shares are almost zero** (median 0.4 per 100 views). These signals push a Reel to
  non-followers, and no caption asks for them. Every trial caption now ends with a send/save ask.
- Mike's native posts (photos/stories via the app) get 35–250 views. Buffer Reels get 3–10x that.
- **Instagram allows only 5 hashtags now.** Trial captions use 3.

### Weekly read — 2026-11-29

Snapshot: `data/ig-posts-2026-11-29.json` (Buffer Reels Oct 25 – Nov 27, 15 Reels).

- **Trials:** none scored yet. Week 1 (T01A–T02B) posts Nov 30 – Dec 5, so the first 72h reads land
  Dec 3 – Dec 8. Running trial median: n/a (0 trials).
- **Main-lane medians, last 35 days:** Correction ~1,600 (2,856 / 2,144 / 1,054 / 589), On the Pads ~1,070
  (530 and 1,602), Sunday Reset ~850 (695 / 805 / 893 / 1,080), 20-Minute Fix ~640 (549–668). Overall median 695,
  median watch 4.7s.
- **New this week:** "Pads don't lie." (Nov 27, On the Pads) hit 1,602 views — the best non-Correction Reel since
  October, and it was a short, punchy first line. The Nov 22 floor-stretch Reset (1,080) got 1.0 saves+shares
  per 100 views, the best Reset so far. The save/send captions start with the Nov 29 Reel, so next week's read
  is the first test of whether they lift that number.
- **Still true:** Correction Reels win, but the Nov 13 "sloppy punches" Correction got only 589 despite the best
  watch time (6.5s). Reach is still the bottleneck, not retention, which is what trials are for.
- **Roadmap change:** none answered yet, so Dec 7 runs the same two hook contrasts on two fresh heavy-bag clips
  (replication). That gives each hook style two clips by Dec 15.

### Weekly read — 2026-12-06

Snapshot: `data/ig-posts-2026-12-06.json` (Instagram, Nov 1 – Dec 6: 15 Buffer Reels plus Mike's app posts).

- **Trials: still no data.** None of the week-1 trials (T01A–T02B, due Nov 30 – Dec 5) shows up in Buffer. The
  only app posts since Nov 29 are stories (Nov 29, Dec 3, Dec 4) and one photo, and no Insights screenshots came in.
  All four are logged `not posted`, with no numbers. **Buffer doesn't seem to return trial reels at all**, so
  scoring depends on Mike's 72h Insights screenshots. If week 1 did go out, the screenshots will still get it scored.
  Running trial median: n/a (0 scored trials). No winner, so the Jan 1 Correction slot keeps its fallback (C01).
- **Main-lane medians, last 35 days (15 Reels):** overall 772 views, median watch 4.7s.
  Corrections ~1,060 (1,060 / 592 / 1,075), On the Pads ~1,220 (572 / 1,873), Sunday Reset ~910
  (698 / 807 / 908 / 1,159 / 1,225), 20-Minute Fix ~600 (551 / 574 / 602 / 679 / 772).
- **Cold open looks like it holds people.** The Dec 4 jab-cross Reel was the first main-feed Reel re-cut with no
  title card and a hook over live movement (`content/hooked/`). Average watch 8.1s, the best since the October jab (11.6s)
  and well above the 4.7s median, with 1,075 views. One Reel isn't proof; the Dec 14 trials test it head to head.
- **"Pads don't lie." kept climbing** to 1,873 views, the top Reel since October. Short, punchy first lines keep winning.
- **Save/send captions haven't moved saves+shares yet:** Nov 29 0.33, Dec 2 0.17, Dec 4 0.0 per 100 views (Nov median
  ~0.2). Watch this for two more weeks before changing the CTA wording (the Jan 4 CTA test covers it).
- Boxing corrections and pad work still beat workouts and mobility on views; mobility Resets are steady mid-pack.

### Weekly read — 2026-12-13

Snapshot: `data/ig-posts-2026-12-13.json` (Instagram, Nov 8 – Dec 13: 16 Buffer Reels plus Mike's app posts).

- **Trials: still zero data after three weeks.** No week-2 trial (T03A–T04B, due Dec 7–12) shows up. The only app posts are
  caption-less video posts a few minutes after each Buffer Reel (96–103 views each, most likely the Reel shared to Story),
  none at the 7:00 PM ET trial times, and no Insights screenshots came in. All four logged `not posted`, no numbers.
  Running trial median: n/a (0 scored). No winner, so the Jan 1 Correction slot went out with fallback C01.
  **The loop is blocked on one thing: Mike's 72h screenshots** (or confirmation that trials aren't being posted).
- **Main-lane medians, last 35 days (16 Reels):** overall 734 views, median watch 5.1s.
  Boxing corrections ~1,060 (1,062 / 596 / 1,213), On the Pads ~1,250 (574 / 1,922), Sunday Reset ~910
  (609 / 809 / 910 / 1,163 / 1,240), workouts and gym form fixes ~615 (511 / 527 / 605 / 625 / 681 / 786).
- **Cold open helps boxing, not workouts.** Of the four hooked cold-open Reels so far, the boxing one held viewers
  (jab-cross, 8.1s watch, 1,213 views); the mobility one was mid (6.3s, 609); the two gym ones were the week's worst
  (abs 4.8s / 511, squat fix 4.3s / 527). The topic matters more than the opening. The Dec 14 trials still test
  the opening head to head.
- **Gym form fixes don't behave like boxing corrections.** The Dec 11 squat fix had a pain-point hook and still got 527.
  "Correction" works because of boxing, not just the fix format. Friday Correction slots should stay boxing.
- **Short and punchy keeps winning:** the two best Reels in the window are 17–22s with a 3–5 word first line.
  That is the case for this week's length test.
- **Saves+shares still near zero** (Dec 6 0.82, Dec 9 0.20, Dec 11 0.0 per 100 views). The Jan 4 CTA test stays on the roadmap.

### Weekly read — 2026-12-20

Snapshot: `data/ig-posts-2026-12-20.json` (Instagram, Nov 15 – Dec 19: 15 Buffer Reels plus Mike's app posts).

- **Trials: four weeks, still zero data.** No trial from weeks 2–3 (T04B rechecked, T05A/T05B due Dec 14–15) shows up.
  Mike's app posts since Dec 13 are all Story-encoded videos with no caption: one a few minutes after each Buffer Reel
  (story shares), plus a 9s one at 12:45 AM ET Dec 17 that matches no trial by caption or time. No screenshots came in.
  T04B/T05A/T05B logged `not posted`; T06A/T06B are under 72h (score Dec 27). Running trial median: n/a (0 scored).
  No winner, so the Jan 8 Correction slot was queued with its fallback (C02 get hit).
  **The loop has produced nothing in four weeks.** Next run, if there is still no trial data, ask Mike directly whether
  trials are being posted at all before building another batch the same way.
- **Main-lane medians, last 35 days (15 Reels):** overall 691 views, median watch 5.6s.
  Boxing and pads ~1,600 (581 / 1,260 / 1,931 / 1,981), Sunday Reset ~915 (659 / 691 / 915 / 1,176 / 1,251),
  workouts and gym/bodyweight fixes ~655 (445 / 589 / 648 / 659 / 690 / 795).
- **Boxing won again.** The Dec 18 double-end bag ("This bag hits back.", hooked cold open, 17s) hit 1,981 views and
  7.5s average watch, the best Reel in the window and the second-best watch time since October. The Dec 16 45-second
  plank challenge was the worst (445, 4.6s). Boxing now holds the top three Reels in the window, all with a short first line.
- **The topic gap is about 2.5x on the main feed** (boxing ~1,600 vs gym/bodyweight ~655). That is the follower read.
  The Dec 28 trials check whether non-followers agree, using the same hook pattern on both sides.
- **Saves+shares still near zero** (Dec 13 0.14, Dec 16 0.0, Dec 18 0.05 per 100 views). The save/send ask in the
  caption isn't moving it. The Jan 4 CTA test stays; if it shows nothing, try the ask burned in on screen at the end.

### Weekly read — 2026-12-27

Snapshot: `data/ig-posts-2026-12-27.json` (Instagram, Nov 22 – Dec 27: 15 Buffer Reels plus Mike's app posts).

- **Trials: nothing to score yet, but the pipe is finally open.** The first Buffer-scheduled trials post this week:
  T09A Mon Dec 28, T09B Tue Dec 29, T10A Thu Dec 31, T10B Sat Jan 2 (all 7:00 PM ET, `manual`; T10B scheduled today
  after moving the Jan 10 pigeon Reel back to draft). First 72h reads land Dec 31 – Jan 5, so the Jan 3 run scores T09
  and the Jan 10 run scores T10. The manual-kit trials T06A–T08B never went out and are logged `not posted`.
  Running trial median: n/a (0 scored).
- **Main-lane medians, last 35 days (15 Reels):** overall 703 views, median watch 5.7s. Boxing and pads ~1,600
  (1,932 / 1,265 / 2,231), Resets ~750 (1,177 / 1,252 / 673 / 751 / 465), workouts and gym/bodyweight fixes ~600
  (796 / 649 / 604 / 703 / 496 / 517), Christmas follow-along flow 578.
- **The double-end bag keeps climbing** (1,981 → 2,231 views, 7.4s watch): 3.2x the median, the outlier of the month.
  It is farmed as trial T11 this week.
- **Holiday hooks flopped.** "Holiday week is coming." (465) and "Traveling for the holidays?" (517) were the weakest.
  New main-lane rule: no seasonal framing in line 1 (PLAYBOOK Instagram rule 5).
- **Christmas flow: 9.7s average watch**, the best on record, on a gentle follow-along. Watch time can be high on
  low-reach Reels; views still follow topic.
- **Saves+shares still near zero** (Dec 20 0.0, Dec 23 0.0, Dec 25 0.52 per 100 views). Six weeks of a caption-only ask
  hasn't moved it. This week's CTA test puts the ask on screen as an end card as well, send vs save.

## The weekly loop

**4 trials a week = 2 concepts × 2 hook variants.** Within a pair, change ONE thing (the burned-in
hook) and keep the clip, caption, hashtags and posting time identical. Post the two variants 24h apart
at the same time.

| Day | Who | What |
|---|---|---|
| Sun | Claude (weekly run) | Pull IG metrics, score last week's trials, update `trials.csv`, build next 4 variants, send Mike the kit |
| Mon | Mike | Post trial A of concept 1 |
| Tue | Mike | Post trial B of concept 1 |
| Thu | Mike | Post trial A of concept 2 |
| Sat | Mike | Post trial B of concept 2 |

Posting time: **7:00 PM ET (8:00 AM Bali next morning)**, the same every time. Main-lane Reels stay on
Sun/Wed/Fri at 8:15 AM ET through Buffer, so trial days never collide with them.

### Scoring (read each trial at 72h+)

Compare trials only with trials, never with main-feed Reels (Buffer's tests: trials usually top out
around a few hundred views).

- **Winner:** views ≥ 1.5× the trial median **and** (average watch ≥ 6s **or** saves+shares ≥ 1 per 100 views).
- **Drop:** views < 0.5× the trial median. A trial under ~50 views is likely duplicate-flagged: rebuild
  it with a different cut, not just a different hook.
- **Pair result:** the variant with more views wins the hook test if it also wins on watch time or
  saves+shares. If they split, call it a tie and retest the hook style on the next concept.

Until Buffer shows trial metrics with watch time, Mike screenshots each trial's Insights at 72h
(views, average watch time, saves, shares, follows). Claude logs them.

### What happens to results

1. **Winning variant → main feed.** It's added to `reels/schedule.md` as the next main-lane Reel
   (Buffer, 8:15 AM ET), at least 7 days after its trial, with the winning hook as the caption's
   first line.
2. **Winning hook style → next concepts.** If pain questions ("ARMS NOT GROWING?") keep beating
   call-outs ("YOU'RE CURLING WRONG"), every new variant leads with that style. The style earns a
   rule after it wins 3 pairs.
3. **Winning concepts get farmed.** Re-trial a winner every 7+ days as a new cut (different trim,
   different hook, or the same script re-shot), until it stops pulling views.
4. **Every 4 weeks, rebalance the main lane** toward whichever format keeps winning.

### Test roadmap (one variable per week)

| Week of | Variable | Pair design |
|---|---|---|
| Nov 30 | Hook wording | Pain question vs call-out (curls); pain statement vs authority (jab) |
| Dec 7 | Hook wording, confirm | Built 2026-11-29 before week-1 results: same contrasts (pain question vs call-out, heavy bag; pain statement vs authority, punch-through) on two fresh bag clips never on IG. Kit: `batches/2026-12-07.md` |
| Dec 14 | Opening | Built 2026-12-06: same words on screen in both variants; A = cold open with the hook burned in over movement, B = the original 2.2s dimmed title card. Clips: "get hit between punches" (07_S10) and "sloppy punches" (18_S18). Kit: `batches/2026-12-14.md`. Hook-wording result (Nov 30 / Dec 7) still pending screenshots, so these hooks reuse each clip's own title words to keep wording out of the test |
| Dec 21 | Length | Built 2026-12-13: same cold open and hook in both; A = full clip, B = stops on the first payoff rep. Clips: "coaching on the pads" (45_B09, 24.8s vs 6.4s) and "chin down on the pads" (15_S15, 10.3s vs 7.0s). Kit: `batches/2026-12-21.md`. Hook wording (Nov 30 / Dec 7) and opening (Dec 14) still unscored: no screenshots |
| Dec 28 | Topic | Built 2026-12-20, no trial data yet, so two boxing-vs-bodyweight pairs with the same pain-question pattern and the same caption: T09 "YOUR JAB / YOUR BURPEES FEEL SLOPPY?" (jab S03 vs burpee V08), T10 "NO PARTNER TO HOLD PADS? / NO WEIGHTS FOR SHOULDERS?" (wall pads B11 vs pike push-ups V03). Kit: `batches/2026-12-28.md`. Main lane already leans boxing ~2.5x; this checks non-followers |
| Jan 4 | CTA | Built 2026-12-27: "SEND THIS TO SOMEONE WHO BOXES" vs "SAVE THIS FOR YOUR NEXT SESSION", burned in as a 3s end card and as the caption's ask line; hook, clip and the rest of the caption identical. Clips: double-end bag (32_Z01, the Dec 18 main-lane outlier, 2,231 views) and jab-cross stance (34_V07, Dec 4 main 1,265 / 8.0s). Kit: `batches/2027-01-04.md`. Topic test (T09/T10) scores Jan 3–10 |
| Jan 11 | Read T09/T10 (topic) first. If boxing wins for non-followers too, Jan 11 runs hook wording on two more boxing clips (the Nov 30 test that never posted); otherwise audio | |
| Jan 18+ | Audio | Original audio vs a trending sound added in the app |

## Changes applied 2026-11-28 (Mike: "make all of the necessary updates for growth")

1. **Weekly loop is automated.** The Sunday Buffer refill now also scores trials, updates this file,
   builds next week's 4 variants and pushes Mike the kit.
2. **Every main-lane caption asks for a save or a send**, and most also ask a question. Saves and
   shares are the signals that carry a Reel to non-followers, and they were near zero. Applied to the
   7 Reels already in Buffer (Nov 29 to Dec 13) and to every `ready` entry through January.
   Buffer's free plan rejects first comments ("requires a paid plan"), so the question goes in the caption.
3. **January rebalanced toward what wins.** Every Friday is a Correction slot: the latest trial winner,
   or else a fresh cold-open cut of an October winner (`content/reels/corrections/` C01–C05: punch
   harder, get hit, lunges, chin, sloppy return). Wed = gym form fixes/core, Sun = mobility reset.
   Five lower-priority mobility clips moved to the backlog.
4. **The Friday corrections carry the VIP coaching CTA.** They draw the most views from the
   right people, so they're the conversion post of the week.

## Changes applied 2026-12-14 — January Reels brought to house standard

The January batch (files 26–39, cut 2026-11-17) predates both the cold-open change and the
length read. Audited every Reel still ahead of us and re-cut nine of them into
`content/reels/cut/`. Originals are untouched.

| Reel | Was | Now | Hook burned in |
|---|---|---|---|
| Jan 3 ankle rolls | 61.8s | 18s | STIFF ANKLES? / FIX THEM LYING DOWN. |
| Jan 6 lat pulldown | 35.0s | 18s | BACK NOT GROWING? / STOP PULLING WITH ARMS. |
| Jan 10 reclined pigeon | 45.6s | 18s | HIPS TIGHT FROM SITTING? |
| Jan 13 cable row | 29.5s | 18s | ROWING WITH YOUR ARMS? / THAT'S THE MISTAKE. |
| Jan 17 neck mobility | 77.2s | 20s | NECK STIFF BY 3PM? |
| Jan 20 core combo | 49.6s | 20s | ABS NOT BURNING? / SWITCH MID-SET. |
| Jan 24 knee twist | 65.8s | 18s | LOWER BACK TIGHT? / DO THIS BEFORE BED. |
| Jan 27 hip flexor | 29.6s | 18s | SITTING ALL DAY? / YOUR HIPS NEED THIS. |
| Jan 31 neck stretch | 56.0s | 20s | SLEPT ON IT WRONG? |

**Three faults fixed, in order of how much they cost:**

1. **No hook at all.** Every one of these opened on silent live action with nothing on screen.
   The hooked Reels running since Dec 4 all carry a burned-in hook over the opening. The January
   batch was the only lane still shipping without one.
2. **Dead lead-in.** Most opened on an empty mat with Mike walking into frame and getting into
   position — 3 to 4 seconds of nothing, against a median watch time of ~5s. Each cut now starts
   on the first rep.
3. **Length.** 30–77s clips where the median viewer leaves at 5s. These are single-move
   demonstrations: the instruction lands in the first few reps and then repeats, so 18–20s loses
   no information. Each cut ends mid-rep, which loops cleanly.

**What the evidence does and doesn't support.** Faults 1 and 2 are straightforwardly wrong against
the house standard, and fixing them costs nothing. Fault 3 is the softer call: "best Reels are
17–22s" is confounded, because the short ones are also boxing corrections, and the Dec 13 read
already warned that topic matters more than format (the Dec 11 squat fix had a pain hook and still
got 527). The honest case for shortening is not that it lifts views, it is that a 77s clip delivers
6% of itself before the median viewer leaves. **Do not read a January bump as proof the length
test is settled** — the Dec 21 trial pair (T07/T08) is still the only clean read on length, and it
is unscored.

Hook wording follows the proven pain-question style ("ARMS NOT GROWING?"). That style has still
never been confirmed by a scored trial — three weeks of trials have returned no data because the
72h screenshots have not come in. These hooks are built on the main-lane read, not a trial result.

**Not touched:** the long YouTube Shorts (several 30–65s, through Jan 7). Every number behind
this change is Instagram. There is no YouTube retention data in the repo, and Shorts tolerate
longer runtimes, so applying an Instagram read to them would be guessing.

## Mike's in-app growth habits (the parts no scheduler can do)

These cost a few minutes and move the numbers the most:

- **First 30–60 minutes after each Reel posts:** reply to every comment with a question back. Replies
  double the comment count and tell Instagram the post is starting conversations.
- **Share every main Reel to your Story** with a poll or question sticker. Followers who missed it see it,
  and story taps count as engagement.
- **Trials:** when you upload, you can add a trending sound at low volume under the original audio.
  That's the planned "Audio" test, so log which ones have it.
- **Pin your 3 best Reels** to the top of the grid (the jab, curls and "get hit" Reels from October)
  so new visitors from trials see your strongest work first and follow.
- **Bio:** one line saying what you get by following ("Boxing + form fixes from a 15-year coach. New
  fix every Friday."), then the VIP link.
- **DM everyone who comments "DONE"** with a quick congrats. It builds relationships and is where
  VIP clients come from.

## Sources

- Buffer: [Instagram trial reels: how they work + what I learned testing them](https://buffer.com/resources/instagram-trial-reels/) (Nov 2026)
- Buffer Help: [Scheduling Instagram posts, reels, stories](https://support.buffer.com/articles/scheduling-instagram-posts-reels-stories-and-notifications-3XA98S9Q5p)
- Buffer API: [InstagramPostMetadataInput.trialReelGraduationStrategy](https://developers.buffer.com/types/InstagramPostMetadataInput.html)
- Meta: [IG User Media, `trial_params`](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media.md); [Trial reels announcement](https://about.fb.com/news/2024/12/trial-reels-try-content-non-followers-first/)
- Viral Slice Co.: [Run it like a split test](https://viralsliceco.com/blog/instagram-trial-reels-strategy)
- Mindwand: [The farming method](https://mindwand.com/blogs/instagram-trial-reels-strategy-2026)
- Elizabeth Marberry: [Trial reels strategy and new hashtag limits](https://www.elizabethmarberry.com/podcast-episodes/104-new-instagram-updates-2026)
