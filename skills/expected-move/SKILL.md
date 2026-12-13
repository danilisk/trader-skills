---
name: expected-move
description: Turn implied volatility, the VIX or an at-the-money straddle into the price range the options market is pricing for today, this week or any number of days. Use when the user asks for the expected move, the implied range, "how far can SPX/SPY/QQQ move today", or wants 0.5/1/2 standard deviation bands for a plan.
---

# Expected move

Turn a volatility number into a price range. This is arithmetic on numbers
the user gives you. It is a range of what is priced in, never a forecast.

## 1. Get the inputs

Ask for whatever is missing, in one message:

- **Price** of the underlying (index level, ETF or stock price).
- **One volatility source**, in this order of preference:
  1. the **at-the-money straddle** price for the expiry they care about
     (most direct: it is what the market charges for the move);
  2. **implied volatility** of that expiry, in percent;
  3. the **VIX** (only for SPX/SPY, and it is a 30-day number, so it is
     rough for a single day).
- **Time**: days to expiry, or for a same-day (0DTE) question, the hours
  left in the regular session (09:30-16:00 ET).

Use the numbers the user gives you. If they ask you to look a value up, use
their own broker platform or an official source they can access. Do not
scrape websites whose terms forbid it, and say where each number came from.

## 2. Compute

Run the script next to this file (standard library Python, no network):

```
python em.py --price 6000 --straddle 42
python em.py --price 6000 --iv 16 --days 1
python em.py --price 6000 --vix 16 --hours 3.5
python em.py --price 6000 --iv 16 --days 5 --basis 252 --json
```

If you cannot run Python, use the same formulas:

- from IV: `move = price x IV x sqrt(days / 365)` (or `/ 252` with trading days;
  the days and the denominator must match)
- from a straddle: `move = straddle / 0.8`
- hours left today: `days = hours / 6.5` with basis 252

## 3. Answer

Give a small table:

| Band | Move | Range |
|------|------|-------|
| 0.5 SD | +/- … | low - high |
| 1 SD | +/- … | low - high |
| 2 SD | +/- … | low - high |

Then two short lines:

- Which method was used and where each input came from.
- "Under a normal curve price stays inside 1 SD about 68% of the time. Real
  markets have more large moves than that, and the edges of the range are
  not support or resistance."

Do not say price "will" reach or hold any band. If two sources disagree
(say the VIX gives a wider range than the straddle), show both and say why:
the VIX is a 30-day average, the straddle is the expiry itself.

More: https://dugrilab.com/learn/expected-move?utm_source=github&utm_medium=skill&utm_campaign=trader_skills
