# Trader skills for Claude Code and other AI agents

Three small, free skills for options and index traders. They do arithmetic
and structure on numbers **you** give them. They fetch no market data and
give no signals.

| Skill | What it does |
|-------|--------------|
| `/expected-move` | Turns a straddle price, implied volatility or the VIX into 0.5 / 1 / 2 standard-deviation ranges for today, the rest of today, or any number of days. |
| `/day-plan` | Writes a one-page plan before the open: your levels sorted into one map, at most three scenarios, each with a "wrong if", no-trade windows around scheduled releases, and your risk limits. |
| `/0dte-checklist` | Eight checks before a same-day options trade: defined risk, size from your account and daily loss limit, time left, break-even against the expected move, events, exit plan. It says "no trade" when the numbers say so. |

## Install

**Claude Code (plugin):**

```
/plugin marketplace add dugrilab/trader-skills
/plugin install trader-skills@dugrilab
```

**Claude Code (copy):** copy the folders in `skills/` to `~/.claude/skills/`
(or `.claude/skills/` in a project).

**Any other agent** (Codex, Cursor, ChatGPT, …): give it the `SKILL.md` you
want, or paste its text into the agent's instructions. The Python scripts
use only the standard library and need no network.

## Try it

```
/expected-move SPX 6000, 0DTE straddle 42
/day-plan SPX tomorrow: prior day 6012 / 5961 / 5990, overnight 6004-5978, CPI 08:30 ET
/0dte-checklist 25k account, 1% risk, SPX 5 wide put credit spread for 1.10, down 300 today, limit 750
```

The scripts work on their own too:

```
python skills/expected-move/em.py --price 6000 --vix 16 --hours 3.5
python skills/0dte-checklist/size.py --account 25000 --risk-pct 1 --width 5 --credit 1.10
```

## What these skills will not do

- Predict direction, call a level "support", or quote a win rate.
- Size a trade with undefined risk, or above your own limits.
- Scrape websites. Use numbers from your broker or official sources.

Not investment advice. Options can lose their full value quickly; same-day
options can do it within minutes.

## Tests

```
python -m unittest discover -s tests
```

## About

Made by [DugriLab](https://dugrilab.com/?utm_source=github&utm_medium=skill&utm_campaign=trader_skills),
which builds options-positioning tools for SPX traders. Free, browser-only
calculators: [options](https://dugrilab.com/tools/options-calculator?utm_source=github&utm_medium=skill&utm_campaign=trader_skills),
[prop firm limits](https://dugrilab.com/tools/prop-firm-calculator?utm_source=github&utm_medium=skill&utm_campaign=trader_skills),
[Monte Carlo](https://dugrilab.com/tools/monte-carlo-simulator?utm_source=github&utm_medium=skill&utm_campaign=trader_skills).

MIT licence.
