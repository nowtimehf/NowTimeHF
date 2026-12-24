# Growth playbook (all platforms)

Started 2026-12-24 when Mike asked for posts to be improved continuously, kept in sync with what is trending and
going viral, and benchmarked against others in his industry, on every platform, with changes made without further
approval. The weekly refill runs the **growth pass** below every Sunday and updates this file.

**Order of evidence:** Mike's own numbers first, then platform-wide studies, then trend roundups. Where his data and
an industry study disagree, his data wins, and the disagreement is written down so it can be re-tested.

Snapshots: `content/analytics/` (YouTube, LinkedIn) and `content/reels/trials/data/` (Instagram).

## What Mike's own data says (as of 2026-12-24)

### LinkedIn (Sep 1 – Dec 23, 53 posts)
- **Two text-only posts carried the account.** Dec 2 "The resignations you'll receive in January are being decided this
  month." 533,443 impressions, 404,285 reach, 774 reactions, 29 comments. Dec 11 "When a burned-out employee quits, HR
  posts the job. Everyone else pays the bill." 28,652 impressions. Everything else: 1–500.
- **Image-card posts never broke 120 impressions** (15 of 15 with a card at or under 117). Text-only posts beat them
  across the board. Industry studies say images help (+35% within-creator, Flypost; 1.20x reach, AuthoredUp), so this is
  a Mike-specific result, possibly because the cards were the objection series. Rule for now: **text-only**. Re-test a
  card on one strong post a month.
- **What the two winners share:** a timely, counterintuitive first line about resignations and who pays for burnout;
  cost math with a named source (SHRM, Gallup); three concrete actions; a closing question; 250–300 words.
- **Low performers:** "Objection" Q&A posts, offers, stat cards, holiday/ceremonial posts.

### Instagram (Buffer Reels, Nov 15 – Dec 19)
- Boxing and pad work ~1,600 median views vs mobility ~915 vs workouts/gym fixes ~655. Dec 18 double-end bag 1,981
  views, 7.5s watch. Short first lines win. Saves+shares still near zero. Details: `content/reels/trials/STRATEGY.md`.

### Instagram by weekday (Oct 7 – Dec 18, 33 Buffer Reels) — Mike spotted this
- Friday median 1,260 views, Sunday 1,062, Wednesday 668. Fridays carried the boxing Correction slot. Boxing Reels win on
  any day (Sunday Oct 18 curls 3,295, Sunday Oct 25 get-hit 2,856), and non-boxing Fridays sat near 600. So it's mostly
  topic, and Wednesday was the all-workout day. Change 2026-12-24: January Wednesdays (Jan 13, 20, 27) are now boxing
  and pad work; the three gym Reels moved to the backlog. Next read: does Wednesday rise when it carries boxing?

### YouTube Shorts (Oct 14 – Dec 23, 70 Shorts)
- **Top:** How to Punch Harder 1,392; pads round 1,195; wall pads (hooked) 1,094; get hit between punches 1,094;
  Stop Pulling the Bar Behind Your Neck 1,062; double-end bag 1,016; sloppy punches 995; jab 894.
- **Bottom:** app promos (2 and 18 views), talking-head "T" series (8–52), pike push-ups 9.
- **Long single-move clips underperform** (61s ankle rolls 266, 44s flow 295, 47s plank 56).
- **Titles that name a mistake or a fix win** ("How to Punch Harder", "Stop Pulling the Bar Behind Your Neck").

## What the industry research says (Dec 2026)

- **LinkedIn:** 1–2 hashtags no effect, 3–5 −8%, 6+ −6% (Flypost, 116K posts, Oct 2025 – Sep 2026). Personal-story
  posts +33%, concrete detail +15%, generic advice −13% (Flypost). Link posts −13% (Flypost). Text posts 1,000+
  characters 1.18x reach (AuthoredUp). Top wellness creators use two short contrasting opening lines, numbered lists,
  one-line statements and a question (MagicPost, Nov 2026). Widely shared burnout lines move blame from hours to load:
  "Most burnout isn't from working too hard. It's from carrying too much." (Dr. Elizabeth Lindsey, 6,470 likes).
- **Instagram:** most trending Christmas tracks are label music, likely unavailable to business accounts; original audio
  is the safe default (SocialPilot, Dec 14). "Stop doing X" hooks are now saturated; mechanism-first hooks
  ("your knees cave because your hips are weak") beat promises (CreatorHouse). "You're doing X wrong (the fix takes 2
  seconds)" and authority hooks ("15 years of coaching...") still listed as top fitness formats (Superdirector, Dec 14).
  January formats: 2026 recap montages, "if your plan starts with five gym days, start with three" (New Engen, Superdirector).
- **YouTube Shorts:** title is a ranking signal again; use the phrase people search ("How to fix X") (Socialync).
  Hook in the first 2 seconds; completion and rewatches drive reach; 20–35s for quick tips (VidCola), 15–45s (Kompozy);
  loop endings help under 35s. 1–3 hashtags.
- Vendor sources; treat numbers as directional. Full notes and URLs at the bottom.

## Rules now in force

### LinkedIn
1. Text-only by default. No card images unless running the monthly card re-test.
2. Two hashtags.
3. First line: a timely, counterintuitive claim or a "who really pays" reframe. Not "Objection:" framing, not
   "Last post of the year".
4. Body: one cost figure with a named source, three concrete actions, a closing question. 1,000–1,500 characters.
5. **Ride every outlier.** When a post does 10x the median, queue a follow-up within 3–5 weeks that references it
   ("In December I wrote... Over 400,000 people saw it") and moves the story forward. Done 2026-12-24 for the Jan 4 slot.
6. Never invent comments, client results or numbers. Quote only what the data shows.

### Instagram
1. Boxing and pad work first; Friday Correction slots stay boxing.
2. Caption line 1 repeats or sharpens the burned-in hook, and leads with the mechanism or the pain, not "Stop doing X".
3. 3 hashtags including #NowTimeFitness. Save or send ask at the end.
4. Original audio unless Mike adds a sound in-app.

### YouTube Shorts
1. Prefer the hooked 18–35s cut of a clip (`content/reels/cut/`, `content/hooked/`) over a long original. Trim any
   single-move clip over 35s with `scripts/make_reel_cut.sh` before queueing.
2. Title = the pain or mistake plus the fix, in searchable words, matching the on-screen hook.
   ("Hips Tight From Sitting? Pigeon Pose Without the Knee Pain").
3. Skip app promos and talking-head clips; they got 2–52 views.
4. Buffer enforces more than 24 hours between Shorts; schedule at 1:00 AM Bali (12:00 PM ET), each one 20 minutes later
   than the last.

## The weekly growth pass (run by the Sunday refill)

1. Pull metrics for all three channels (Instagram 35 days, LinkedIn and YouTube 60 days), save snapshots, and update the
   "own data" section above. Flag any post at 3x+ its channel median as an outlier.
2. One fresh research sweep (web search, a few pages): platform algorithm changes, trending formats and sounds for
   fitness/boxing, and what the top boxing coaches and workplace-wellbeing creators are posting this week. Add dated
   notes with URLs. Learn from their structure; never copy their words, footage or branding.
3. Improve everything already queued in Buffer against the rules: sharpen first lines and titles, fix hashtags, swap in
   better cuts. Keep facts, offers, prices and dates exactly as written; never add claims Mike hasn't made.
4. Ride outliers: write the follow-up post for any outlier into the next suitable slot.
5. Log every change (post, before → after, why) in `content/buffer-status.md`.

## Change log

- **2026-12-24:** LinkedIn: removed card images from 5 queued posts (Jan 1, 6, 8, 11, 13), trimmed every queued post to
  2 hashtags, rewrote the Dec 30 opener ("You shouldn't sign a year with any wellness vendor. Including me."), and turned
  the Jan 4 slot into a follow-up to the Dec 2 viral post. Instagram: Jan 6 and Jan 10 first lines now match their
  burned-in hooks. YouTube: Dec 26/28/29/30 Shorts swapped from 30–51s originals to the 18–20s hooked cuts with
  pain-plus-fix titles; Dec 25 retitled "Do This Before Every Workout (Knee Hug + Quad Pull)".

- **2026-12-24 (later):** every LinkedIn post rewritten to the winning pattern. The 7 still in Buffer (Dec 28 – Jan 13)
  were edited in place, the 7 January drafts (Jan 15–29) were rewritten in the repo, and 6 new February posts were added
  (Feb 1–12, Mon/Wed/Fri). Script and texts: `content/growth/linkedin-rewrites-2026-12-24.py`. Instagram: boxing Wednesdays (above).

## Sources

- Flypost, LinkedIn algorithm study (116K posts): https://www.flypost.io/learn/linkedin-algorithm-study-data
- AuthoredUp, best-performing LinkedIn content: https://authoredup.com/blog/best-performing-content-on-linkedin
- Hootsuite, LinkedIn algorithm 2026: https://blog.hootsuite.com/linkedin-algorithm/
- MagicPost, top LinkedIn wellness creators: https://magicpost.in/blog/top-linkedin-creators-wellness
- Favikon, workplace well-being influencers: https://www.favikon.com/blog/top-workplace-well-being-influencers-us
- Modash, US boxing influencers: https://www.modash.io/find-influencers/united-states/boxing
- SocialPilot, Reels trends Dec 2026: https://www.socialpilot.co/blog/instagram-reels-trends
- CreatorDB, trending Instagram audio: https://creatordb.app/free-tools/trending-instagram-audio/
- New Engen, New Year trends: https://newengen.com/insights/new-years-tiktok-instagram-trends/
- Superdirector, fitness Reels hooks: https://superdirector.app/hooks/reels/fitness
- CreatorHouse, fitness Reel hooks: https://creatorhouse.app/blog/instagram-reel-hooks-fitness-2026
- Socialync, Shorts algorithm 2026: https://www.socialync.io/blog/youtube-shorts-algorithm-2026
- VidCola, Shorts length: https://www.vidcola.com/blog/youtube-shorts-length
- Kompozy, Shorts best practices: https://kompozy.io/how-to/youtube-shorts-best-practices
