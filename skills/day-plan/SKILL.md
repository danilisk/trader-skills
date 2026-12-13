---
name: day-plan
description: Build a written trading plan for one session before the open, from the user's own levels (prior day high/low/close, overnight range, expected move, their key levels) and the day's scheduled events. Use when the user asks for a day plan, morning plan, game plan, pre-market prep or "what am I watching today".
---

# Day plan

Write a one-page plan for one session. A plan says where you will act and
what proves you wrong. It does not predict the day. Keep it short enough to
read in one minute before the open.

## 1. Collect the inputs

Ask once, in one message, for what is missing. Accept partial answers; leave
out a section rather than inventing numbers.

- Instrument and date (e.g. SPX, 2026-12-14).
- **Prior day:** high, low, close.
- **Overnight / pre-market:** high, low, current price.
- **Expected move** for today: the user's number, or compute it with the
  `expected-move` skill if they give a straddle, IV or VIX.
- **Their own levels** (any source they use: volume profile, gamma levels,
  round numbers, weekly high/low). Write down where each came from.
- **Scheduled events** today with times (CPI, jobs report, Fed decision,
  speeches, big earnings). If the user wants you to check, use official
  release calendars (bls.gov, federalreserve.gov, bea.gov, the company's
  investor relations page) and give the source. Never guess a release time.
- **Their rules:** max loss for the day, max trades, size per trade,
  times they do not trade.

All numbers come from the user or from sources they can legally use. Do not
scrape sites whose terms forbid it.

## 2. Build the map

Sort every level from highest to lowest into one list. Mark:

- the **1 SD expected-move edges** (price +/- move),
- **gaps**: is the open above or below the prior day's range?
- **clusters**: two or more levels within a small distance (say 0.1% of
  price) count as one zone; show it as a range, not a line.

## 3. Write the plan

Use exactly this shape:

```
DAY PLAN  <instrument>  <date>
Context   <one line: open vs prior range, expected move, events with times>

Levels (high -> low)
  <price>  <name>  (<source>)
  ...

If price holds above <zone>:   <what I look for>   Wrong if: <price/time>
If price loses <zone>:         <what I look for>   Wrong if: <price/time>
If price stays inside <a>-<b>: <what I do (often: nothing)>

No-trade windows  <e.g. 5 min either side of 08:30 ET CPI; last 15 min>
Risk              max loss today <x>, max <n> trades, size <s>; stop after <k> losses
After the close   write what happened at each level, hit or miss
```

Rules for the text:

- Every scenario has a "Wrong if". A scenario without one is removed.
- Use "I look for", never "price will". Levels are places to pay attention,
  not places price must react.
- At most three scenarios. If there are more, the plan is too wide.
- Do not add levels the user did not give or you did not compute.

## 4. After the session (if the user comes back)

Go through each level and scenario: touched or not, what price did there,
did the user follow the plan. Record misses as plainly as hits. That record
is what tells them, over weeks, which of their levels deserve attention.

More: https://dugrilab.com/learn?utm_source=github&utm_medium=skill&utm_campaign=trader_skills
