---
name: 0dte-checklist
description: Walk through a pre-trade checklist for a same-day-expiry (0DTE) options trade on SPX, SPY or QQQ - defined risk, size from the account and daily loss limit, time left, event risk, exit plan - and refuse to size a trade that breaks the user's own rules. Use when the user is about to place a 0DTE trade, asks "should I size this", "how many contracts", or wants a 0DTE checklist.
---

# 0DTE checklist

Same-day options lose value fast and can go to zero within minutes. This
checklist does not judge direction. It checks that the trade is sized and
planned so that being wrong is survivable. Be direct: if a check fails,
say so and say what would fix it.

## The checks

Go through them in order. Ask for what is missing in one message.

1. **Defined risk.** What is the most this position can lose? Long option:
   the premium x 100. Credit spread: (width - credit) x 100. A naked short
   option has no defined max loss: say so, and do not size it.
2. **Size.** Run the script next to this file (standard library, no network):

   ```
   python size.py --account 25000 --risk-pct 1 --max-loss 180
   python size.py --account 25000 --risk-pct 0.5 --width 5 --credit 1.10 --daily-limit 750 --lost-today 300
   ```

   If it prints STOP or 0 contracts, the answer is no trade at this size.
3. **Daily limit.** How much has the user lost today, and what is their
   max for the day? If one more full loss would break it, stop.
4. **Time.** How long until the close (16:00 ET; SPX dailies settle on the
   close)? Time decay is fastest in the last hours, so a long option needs
   the move soon. Ask by what time the trade must work.
5. **Expected move.** Compare the strike or the break-even with today's
   remaining expected move (`expected-move` skill, `--hours`). A long option
   whose break-even sits beyond 1 SD needs an unusually large move: say it.
6. **Event risk.** Is a scheduled release or speech before the exit time?
   Ask the user, or check the official calendar if they want you to.
7. **Exit plan.** Write down three numbers before entry: the price or loss
   that says "wrong", the target, and the latest time out.
8. **Why this trade.** One sentence from the user. If the reason is "to win
   back today's loss", flag it and suggest stopping for the day.

## The answer

```
0DTE CHECK  <symbol> <structure> <strikes>  <time>
Max loss / contract   <x>          [OK | NO: undefined]
Size                  <n> contracts, risk <y> = <p>% of account
Daily limit           <left> left  [OK | STOP]
Time to close         <h> h, must work by <time>
vs expected move      break-even <b>, 1 SD edge <e>   [inside | beyond]
Events before exit    <none | list>
Exit                  wrong at <w>, target <t>, out by <time>
Verdict               PASSES THE CHECKLIST | DOES NOT PASS: <reasons>
```

"Passes the checklist" means the risk is planned. It does not mean the
trade will work; say that once, plainly.

Never call a trade high-probability, never quote a win rate, and never
suggest a size bigger than the script gives.

More: https://dugrilab.com/learn/0dte-options?utm_source=github&utm_medium=skill&utm_campaign=trader_skills
Free calculators (options payoff, prop firm limits, Monte Carlo):
https://dugrilab.com/tools/options-calculator?utm_source=github&utm_medium=skill&utm_campaign=trader_skills
