#!/usr/bin/env python3
"""Position size for a defined-risk options trade, with a daily loss limit.

Standard library only. No market data is fetched.

Examples
  python size.py --account 25000 --risk-pct 1 --max-loss 180
  python size.py --account 25000 --risk-pct 1 --max-loss 180 --daily-limit 750 --lost-today 300
  python size.py --account 25000 --risk-pct 0.5 --width 5 --credit 1.10       # credit spread
"""
import argparse
import json
import math
import sys

MULTIPLIER = 100  # SPX/SPY/QQQ equity and index options


def spread_max_loss(width, credit, multiplier=MULTIPLIER):
    """Max loss of one credit spread: (width - credit) x multiplier."""
    if width <= 0 or credit < 0 or credit >= width:
        raise ValueError("need width > credit >= 0")
    return (width - credit) * multiplier


def contracts(account, risk_pct, max_loss, daily_limit=None, lost_today=0.0):
    """Whole contracts such that one full loss stays inside both limits."""
    if account <= 0 or risk_pct <= 0 or max_loss <= 0:
        raise ValueError("account, risk_pct and max_loss must be positive")
    budget = account * risk_pct / 100.0
    left_today = None
    if daily_limit is not None:
        left_today = max(0.0, daily_limit - lost_today)
        budget = min(budget, left_today)
    n = int(math.floor(budget / max_loss + 1e-9))
    return {"contracts": n, "risk_budget": round(budget, 2),
            "risk_if_wrong": round(n * max_loss, 2),
            "left_today": None if left_today is None else round(left_today, 2),
            "stop_for_today": left_today is not None and left_today < max_loss}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--account", type=float, required=True)
    p.add_argument("--risk-pct", type=float, required=True, help="percent of account per trade")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--max-loss", type=float, help="max loss of ONE contract/spread, in dollars")
    g.add_argument("--width", type=float, help="credit spread width in points (use with --credit)")
    p.add_argument("--credit", type=float, help="credit received per spread, in points")
    p.add_argument("--daily-limit", type=float, help="max loss allowed for the whole day")
    p.add_argument("--lost-today", type=float, default=0.0)
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if a.width is not None:
        if a.credit is None:
            p.error("--width needs --credit")
        max_loss = spread_max_loss(a.width, a.credit)
    else:
        max_loss = a.max_loss
    r = contracts(a.account, a.risk_pct, max_loss, a.daily_limit, a.lost_today)
    r["max_loss_each"] = round(max_loss, 2)
    if a.json:
        print(json.dumps(r))
        return 0
    print("Max loss per contract: %.2f" % max_loss)
    print("Risk budget this trade: %.2f" % r["risk_budget"])
    if r["left_today"] is not None:
        print("Left in today's loss limit: %.2f" % r["left_today"])
    if r["stop_for_today"]:
        print("STOP: one more full loss would break the daily limit. No trade.")
    elif r["contracts"] == 0:
        print("0 contracts: one contract risks more than the budget. Smaller structure or no trade.")
    else:
        print("Contracts: %d  (lose %.2f if it goes fully wrong)" % (r["contracts"], r["risk_if_wrong"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
