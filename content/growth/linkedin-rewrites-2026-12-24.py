#!/usr/bin/env python3
"""LinkedIn rewrite pass 2026-12-24: every post follows the pattern of the Dec 2 (533K impressions) and
Dec 11 (28.6K) winners. See content/growth/PLAYBOOK.md. Run from the repo root to (re)write draft bodies."""
import re, pathlib

POSTS = {}

POSTS["dec-resolution-business-model"] = ("2026-12-28", """The motivation filling gyms this week will be mostly gone by February. Plan your wellness program for the February version of your people.

January is the best month of the year for sign-ups. Gyms know it. Apps know it. Wellness vendors know it.

But motivation is a terrible system. It shows up when it wants to and leaves when the inbox fills back up. A program built on January energy looks great in a January report, then slides toward the industry average: 6–8% participation.

And the people who drift away first are usually the ones who needed it most. Someone already running on empty doesn't have spare energy for a 30-day challenge.

You can't make motivation last. You can build something that doesn't need it.

Three things to set up before January 4:

Start smaller than people expect. Ten minutes, not an hour.
Put it on the calendar, so showing up doesn't depend on how someone feels that day.
Plan a check-in for week two, when the drop happens, not another motivational email in week six.

Fifteen years of coaching taught me this long before I worked with companies: people don't change when they're inspired. They change when someone builds the structure and then checks in.

Who on your team will quietly drop off by February?

#EmployeeEngagement #HRLeadership""")

POSTS["dec-january-pilot"] = ("2026-12-30", """Most companies will sign a 2027 wellness contract without knowing who will actually use it.

That's how you end up at the industry average: 6–8% participation, paid for 100%.

It's not that the programs are bad. It's that nobody tests them on their own people first. The demo looks great. The case studies look great. Then February comes and you find out what your team actually does with it.

You shouldn't sign a year with any wellness vendor, including me, until you've seen that.

That's why I'm booking Pilot Sprints for January and February:

One 60-minute live workshop for your team. Battle-Tested Resilience, The Executive Athlete, or Mindfulness at Work.
Thirty days of platform access for everyone who attended.
An engagement report at day 30: who used it, how often, where people dropped off. Aggregate only. No individual health data.

$1,500–$2,500 depending on headcount. One time. No contract after it.

If the numbers are good, you walk into Q1 with evidence. If they aren't, you've learned something real about your team for the cost of one workshop.

Last post of the year. Thank you to everyone who read, commented and pushed back on these posts. The objections made the work better.

Comment PILOT and I'll send you what it looks like for your headcount.

#CorporateWellness #HRStrategy""")

POSTS["jan-no-other-way"] = ("2027-01-01", """Today, a lot of your people will make a resolution. For some of them, it's whether to stay.

New Year's Day is a natural reset. People look back at the year and ask what they want to be different. For someone who spent Q4 running on empty, the honest answer might be: not this job.

They won't say it this week. They'll come back Monday, nod through the first meeting, and start looking.

Replacing one of them costs 6–9 months of their salary. (SHRM) Usually it's the reliable one who stopped raising their hand in October.

You can't control anyone's resolution. You can make sure the first week back gives them a reason to rethink it.

Three things for the first week of January:

A real 1:1 with each direct report that isn't about Q1 targets.
One question in it: "What do you want to be different this year?"
Act on one answer, visibly, before the end of January.

My company is called Now Time. NOW: No Other Way. TIME: Time Is My Everything. If there's ever a week to act on that, it's this one.

What's one thing you'll change for your team in the first week back?

#Leadership #EmployeeRetention""")

POSTS["obj-19-after-q1"] = ("2027-01-04", """In December I wrote that the resignations you'd get in January were being decided that month.

Over 400,000 people saw it. By far my most-read post.

This is the week those letters start landing. So here's the follow-up.

If one lands on your desk, the decision is weeks old. You probably won't talk them out of it. But you can stop the next one.

Ask the person leaving one question: "When did you decide?" Then ask what happened that week.

Look at who has gone quiet since. The people who stopped showing up to optional things in Q4 are your next letters.

And do the math before anyone says "let's revisit wellness after Q1." One backfill costs 6–9 months of that person's salary. (SHRM) By April you're not revisiting wellness. You're backfilling.

Waiting until after Q1 isn't saving money. It's choosing which bill you pay.

If you've already had a resignation this month, what did you learn from it?

#EmployeeRetention #HRLeadership""")

POSTS["jan-76-percent"] = ("2027-01-06", """Your burnout problem isn't the 8 people who use your wellness program. It's the 90 who don't.

76% of employees experience burnout at work at least sometimes. (Gallup) Read that as a headcount. On a 10-person team, that's 7 or 8 people. At 120 employees, it's about 90.

Now look at what most companies have built for it. The average wellness program reaches 6–8% of employees. At 120 people, that's 8 or 9.

So the people using the program are rarely the ones costing you money. The cost sits with everyone else. Burned-out employees are 63% more likely to take a sick day. (Gallup) Their team covers the work. Their manager absorbs the delay. None of it shows up on the wellness invoice.

You can't reach 90 people with a program built for 8. But you can redesign it for the 90.

Three changes that do it:

Ten minutes instead of an hour, so it fits a normal day.
Scheduled, not whenever, so it doesn't depend on willpower.
Tracked by team, so a manager sees when their people stop showing up.

If you had to guess, how many people on your team used your wellness benefit last month?

#Burnout #HRLeadership""")

POSTS["obj-20-remote-nobody-joins"] = ("2027-01-08", """Your remote employees aren't disengaged. Your wellness program was built for people who sit near HR.

A lunch-and-learn at noon Eastern, while the West Coast is in its morning standup. A step challenge built around office walks. A "wellness room" in a building they visit twice a month.

That's not a remote engagement problem. It's an office program mailed to everyone else.

And it matters more than it looks. When someone remote burns out, there's no hallway to notice it in. The first signal is often the resignation. Replacing them costs 6–9 months of their salary, same as anyone in the building. (SHRM)

You can't put remote people back in the office. You can stop designing for the office.

Three rules for hybrid teams:

It lives on their phone, not in the building.
It takes 10 minutes, not an hour blocked on the calendar.
It runs at two times, so every time zone gets a real option.

Then measure participation by location. If remote numbers are half of in-office, the design is the problem, not the people.

What's the last wellness event your remote people could actually attend?

#RemoteWork #EmployeeRetention""")

POSTS["jan-vendor-questions"] = ("2027-01-11", """The most expensive wellness vendor isn't the one with the highest price. It's the one nobody uses.

Most programs land at 6–8% participation. You pay for 100%. And because the invoice comes out of HR's budget while the burnout costs land everywhere else, nobody connects the two.

Any vendor can sell access. Very few will sell you usage. These five questions show you which is which. Save this for your next renewal.

1. What's your participation rate at month three, not month one?
2. Can I see a real (anonymized) engagement report?
3. Who on your side notices when my people stop showing up?
4. What do you do about it when they do?
5. What happens if we don't hit the number we agree on?

Watch for vague answers. "Engagement is strong across our client base" is not a number.

I'd ask me the same five. That's the standard I report against.

Which question do vendors dodge most often?

#HRLeadership #BenefitsStrategy""")

POSTS["obj-21-cant-force"] = ("2027-01-13", """Optional wellness is how most companies find out someone was struggling. From their resignation letter.

"We can't force people to participate." Agreed. You shouldn't.

But the Marine Corps taught me there's a big gap between forcing people and leaving it to chance. PT wasn't left to how anyone felt that morning. There was a set time, a formation, and someone who noticed who was missing. The structure did the work, not motivation.

Most corporate wellness is built the opposite way. Optional, unscheduled, anonymous. Nobody counting, nobody noticing. Then we're surprised when 6–8% of people use it, and surprised again when the quiet ones leave.

Only 42% of burned-out employees ever tell their manager. (Mind Share Partners) The rest are counting on someone to notice.

I'm not saying run your office like boot camp. Please don't. Borrow the structure:

A set time on the calendar.
A small, repeatable task.
One person whose job is to notice who's missing.

You don't force it. You schedule it.

Who on your team is responsible for noticing when someone disappears?

#Leadership #VeteranOwned""")

POSTS["jan-42-percent"] = ("2027-01-15", """Your most burned-out employee probably hasn't told you. And the ones who did may have stopped trying.

Only 42% of burned-out employees tell their manager. And 42% of those who do say nothing changed afterward. (Mind Share Partners)

So most of the burnout on your team is invisible by design. Not because people are hiding it. Because they've learned that saying it doesn't help.

It doesn't look like complaints. It looks like cameras off more often. No more volunteering. Fast replies, short answers. "I'm fine," with no follow-up question.

That's expensive. The quiet ones are usually the reliable ones, and replacing one costs 6–9 months of their salary. (SHRM)

You can't make people tell you. You can make it easier to notice.

Three things worth doing this month:

Look at who has stopped showing up to optional things since October.
Ask every manager to name the person they'd least want to lose, then ask when they last had a real conversation with them.
When someone does speak up, change one thing within a week, and tell them you did.

What's the earliest sign of burnout you've seen in someone who never said a word?

#Burnout #EmployeeRetention""")

POSTS["jan-blue-monday"] = ("2027-01-18", """Today is "Blue Monday," the most depressing day of the year. It's made up. The sick days aren't.

Blue Monday started as a travel company's marketing campaign in 2005. You'll see a lot of wellness posts about it today anyway.

Here's the number worth your attention instead: burned-out employees are 63% more likely to take a sick day and 23% more likely to visit the ER. (Gallup)

That isn't one bad Monday. It's every week, and almost none of it lands in HR's budget. The team covers the work. The manager absorbs the delay. The insurance renewal absorbs the rest, a year later.

You don't need a Blue Monday webinar. You need to know where the absences are.

Three things you can do today, for free:

Pull last quarter's unplanned absences by team.
Find the team that's out of line with the rest. That's your burnout map.
Ask that team's manager what changed, and when.

It takes about ten minutes. It's the most useful thing anyone in HR will do on Blue Monday.

Have you ever looked at absence data as a burnout signal?

#Burnout #HRLeadership""")

POSTS["obj-22-managers-not-therapists"] = ("2027-01-20", """Most burnout is noticed by a manager long before it reaches HR. Most managers have no idea what to say when they notice.

"My managers aren't therapists." Correct. They shouldn't try to be.

But they see it first: the slower replies, the missed standup, the person who stopped joking in meetings. Only 42% of burned-out employees will raise it themselves. (Mind Share Partners) The rest depend on a manager asking.

Replacing someone who leaves costs 6–9 months of their salary. (SHRM) That bill lands on the manager's team first, not HR's.

Managers don't need a counseling degree. They need three questions. Save these for your next 1:1:

1. "What's taking more energy than it should right now?"
2. "What's one thing I could take off your plate this week?"
3. "When did you last have a full day off with no messages?"

Ask, listen, act on one answer. Then point to what the company offers, and follow up next week.

Which of the three would get the most honest answer on your team?

#Leadership #Management""")

POSTS["jan-leadership-report"] = ("2027-01-22", """Wellness budgets don't get cut because leadership doesn't care. They get cut because nobody can show who used it.

Most wellness reports lead with satisfaction scores and a testimonial. A CFO skips both. They want to know whether the money reached people, and what happened when it didn't.

Meanwhile the cost of doing nothing is easy to show. One resignation costs 6–9 months of that person's salary. (SHRM) The program that might have caught it gets cut for lack of a number.

Leadership doesn't approve wellness budgets. They approve reports. Here's the one-page format I'd bring to any budget meeting. Save it.

1. Invited: how many people had access.
2. Started: how many used it at least once.
3. Active at week four: how many were still using it a month in.
4. Drop-off point: the week most people stopped.
5. What we changed because of #4.

Line 5 wins the room. It shows someone is running the program, not just paying for it.

If you showed your leadership these five lines today, which one would be hardest to fill in?

#HRLeadership #CorporateWellness""")

POSTS["obj-23-app-reviews"] = ("2027-01-25", """Your wellness app has a 4.8-star rating. Your people still aren't using it.

A star rating measures the people who use the app. It says nothing about the people on your team who never opened it. Those are the ones most likely to burn out, go quiet and leave.

The average wellness program reaches 6–8% of employees. A great app with no one checking usage still lands there. You pay for 100%.

Reviews measure the app. Usage measures your team.

Ask your vendor for three numbers this week:

How many of your people logged in last month.
How many logged in this month.
How many logged in only once.

The third number is the one nobody volunteers. It's also where most of the money goes.

Do you know your team's login numbers off the top of your head?

#CorporateWellness #BenefitsStrategy""")

POSTS["obj-24-prove-it"] = ("2027-01-27", """Every wellness vendor can prove their program works. For someone else's team.

Case studies, testimonials, a big logo slide. None of it tells you what your people will do with it. That's why so many programs end up at 6–8% participation after a full year's contract.

"Prove it works before I sign a contract" is the best objection I get. It's exactly what a pilot is for.

Here's the Pilot Sprint:

One 60-minute live workshop. Your team picks Battle-Tested Resilience, The Executive Athlete, or Mindfulness at Work.
30 days of platform access for everyone who attended.
A report at day 30: who showed up, who came back in week two, who drifted.

One-time fee, $1,500–$2,500. No long-term contract.

If the numbers don't justify scaling, you walk away with the data anyway. That's more than most vendors give you after a full year.

You don't need to trust my pitch. You need to see your own team's numbers.

Comment PILOT and I'll tell you which workshop fits your team.

#CorporateWellness #HRLeadership""")

POSTS["jan-who-never-started"] = ("2027-01-29", """Your January wellness challenge has a leaderboard. The people you need to worry about aren't on it.

January's almost over. The results are in. Don't look at the winners first.

The people at the top were mostly active before January. They're great. They were never your problem.

Your problem is the two lists a leaderboard hides: who never started, and who started and stopped by week two. Those are the people a wellness budget is supposed to reach. They're also the most likely names on your next resignation list, and each one costs 6–9 months of salary to replace. (SHRM)

Three lists to pull this week:

Who never started.
Who started and stopped by week two.
Who's still going.

Then send one message to someone on the second list. Not a reminder. A question: "What got in the way?"

That answer is worth more than every number on the board.

What's the most common reason people on your team stopped?

#EmployeeEngagement #EmployeeRetention""")

NEW = {}
NEW["feb-resignations-become-workload"] = ("2027-02-01", "January resignations become February workload", """January's resignations don't end in January. In February, they become everyone else's workload.

The letter lands. The goodbye happens. Then the work gets split across the people who stayed. Overtime goes up. The backfill takes months. And the team covering for one tired person starts getting tired too.

Replacing one employee costs 6–9 months of their salary. (SHRM) Most of that isn't the recruiting fee. It's the months the team spends carrying an empty seat.

You can't undo a resignation. You can stop it spreading.

Three things to do in the first week of February:

Ask the team that lost someone what they've picked up, and what can be dropped.
Put a date on the backfill and tell them. An end date makes extra work bearable.
Check in on the person who absorbed the most. They're your next risk.

Who on your team quietly took on the most after someone left?

#EmployeeRetention #HRLeadership""")

NEW["feb-exit-interviews-too-late"] = ("2027-02-03", "Exit interviews are three months too late: run stay conversations", """Exit interviews tell you why people left. Three months too late to do anything about it.

By the time someone sits in an exit interview, the decision is old. They've accepted the offer. They're polite. They give you a safe answer, "a great opportunity," and you file it.

The real reason was there months earlier. Only 42% of burned-out employees tell their manager, and 42% of those say nothing changed. (Mind Share Partners) Most people don't leave without warning. They leave after warnings nobody acted on.

Swap the exit interview for a stay conversation. Same honesty, asked while it still matters:

"What would make you leave?"
"What part of your job would you drop tomorrow if you could?"
"What should I stop doing as your manager?"

Fifteen minutes, once a quarter, with every direct report.

When did someone on your team last get asked why they stay?

#Leadership #EmployeeRetention""")

NEW["feb-empty-seat-burnout"] = ("2027-02-05", "Burnout starts with the empty seat next to them", """Burnout rarely starts with the person who burns out. It starts with the empty seat next to them.

One person leaves. Their work gets split. The most reliable person on the team quietly takes the biggest share, because they always do.

Six weeks later, they're the one taking sick days. Burned-out employees are 63% more likely to take one. (Gallup) A few months after that, they're the next resignation.

That's how one departure becomes two. Not because the team is weak. Because nobody redistributed the load on purpose.

You can't stop every first resignation. You can stop the second one.

Three things:

When someone leaves, list their work and decide, out loud, what gets dropped.
Cap how much any one person absorbs, and say who's covering what.
Check in with the person who took the most, two weeks in and again at six.

Who on your team always says yes when work gets redistributed?

#Burnout #EmployeeRetention""")

NEW["feb-ten-minute-conversation"] = ("2027-02-08", "The cheapest retention tool is a scheduled 10-minute conversation", """The cheapest retention tool you have is a ten-minute conversation nobody has scheduled.

Most companies spend real money on engagement surveys, wellness apps and offsites. Then they lose good people who say, on the way out, "Nobody ever asked."

The math isn't close. Replacing one employee costs 6–9 months of their salary. (SHRM) Ten minutes a month with each direct report costs almost nothing.

It doesn't work because it's clever. It works because it's scheduled. Good intentions get cancelled when the week gets busy. A recurring calendar block doesn't.

Three rules for it:

Ten minutes, same time every month, never moved for a project meeting.
Not about deliverables. Ask how they're actually doing.
Write down one thing they said, and bring it up next time.

The Marine Corps taught me that what gets scheduled gets done. That's still true in an office.

When did each person on your team last get ten minutes with you that wasn't about work?

#Leadership #EmployeeRetention""")

NEW["feb-insurance-renewal-burnout-report"] = ("2027-02-10", "Your insurance renewal is a burnout report", """Your health insurance renewal is a burnout report. Most companies never read it that way.

Burned-out employees are 63% more likely to take a sick day and 23% more likely to visit the ER. (Gallup) Those visits don't disappear. They show up later as claims, and then in your renewal.

So the premium increase gets negotiated as an insurance problem. The burnout behind part of it never comes up.

You can't fix claims from the benefits office alone. But you can connect the dots before the next renewal.

Three things to ask this quarter:

Which teams have the highest unplanned absence?
Do those teams line up with your highest turnover?
What, specifically, did you offer those teams last year, and who used it?

If the answer to the last one is "the same thing as everyone else," that's the gap.

Has anyone at your company ever put absence, turnover and claims on the same page?

#BenefitsStrategy #HRLeadership""")

NEW["feb-burned-out-manager"] = ("2027-02-12", "When a burned-out manager quits, you lose the reason others stayed", """When a burned-out manager quits, you don't lose one person. You often lose the reason others stayed.

People leave managers. They also stay for them. The good ones absorb pressure from above so their team doesn't feel all of it.

Which is exactly why they burn out. Managers carry their own work, their team's stress, and the gap between what leadership wants and what the team can do. Very few wellness programs are designed for them.

Replacing that manager costs 6–9 months of their salary. (SHRM) The bigger cost is what happens to their team in the months after.

Three things for your managers this quarter:

Ask them the same check-in questions they're supposed to ask their teams.
Give them one hour a week with no meetings, protected.
Tell them, specifically, what they can say no to.

Who checks in on your managers?

#Leadership #Management""")


def rewrite(slug, body):
    p = pathlib.Path(f"content/drafts/{slug}-linkedin.md")
    s = p.read_text()
    fm_end = s.index("\n---\n", 4) + 5
    fm = s[:fm_end]
    fm = re.sub(r"^card:", "card_retired:", fm, flags=re.M)
    if "rewritten:" not in fm:
        fm = fm.replace("\n---\n", "\nrewritten: 2026-12-24 (viral pattern, text-only; see content/growth/PLAYBOOK.md)\n---\n", 1) if fm.count("---") >= 2 else fm
    p.write_text(fm + "\n" + body.strip() + "\n")


if __name__ == "__main__":
    for slug, (_, body) in POSTS.items():
        rewrite(slug, body)
    for slug, (date, topic, body) in NEW.items():
        p = pathlib.Path(f"content/drafts/{slug}-linkedin.md")
        p.write_text(f"---\ntopic: {topic}\nplatform: LinkedIn\npillar: The Business Case\nscheduled: {date}\ncreated: 2026-12-24\nstatus: draft\nformat: text-only (viral pattern, see content/growth/PLAYBOOK.md)\n---\n\n{body.strip()}\n")
    for d in [POSTS, NEW]:
        for slug, v in d.items():
            body = v[-1]
            print(f"{slug:40} {len(body):5} chars")
