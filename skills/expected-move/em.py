#!/usr/bin/env python3
"""Expected move from implied volatility, a straddle price or the VIX.

Standard library only. No market data is fetched: every number comes from
the person running it.

Examples
  python em.py --price 6000 --iv 16 --days 1
  python em.py --price 6000 --straddle 42
  python em.py --price 6000 --vix 16 --hours 3.5      # rest of today's session
  python em.py --price 6000 --iv 16 --days 5 --basis 252 --json
"""
import argparse
import json
import math
import sys

STRADDLE_FACTOR = 0.8   # ATM straddle ~= 0.8 x one-standard-deviation move
SESSION_HOURS = 6.5     # U.S. regular session, 09:30-16:00 ET


def move_from_iv(price, iv_pct, days, basis=365):
    """One-standard-deviation move: price x IV x sqrt(days / basis)."""
    if price <= 0 or iv_pct <= 0 or days <= 0 or basis <= 0:
        raise ValueError("price, iv, days and basis must be positive")
    return price * (iv_pct / 100.0) * math.sqrt(days / basis)


def move_from_straddle(straddle):
    """One-standard-deviation move from the at-the-money straddle price."""
    if straddle <= 0:
        raise ValueError("straddle must be positive")
    return straddle / STRADDLE_FACTOR


def days_from_hours(hours):
    """Trading-day fraction for hours left in the regular session (basis 252)."""
    if hours <= 0 or hours > SESSION_HOURS:
        raise ValueError("hours must be between 0 and %.1f" % SESSION_HOURS)
    return hours / SESSION_HOURS


def ranges(price, one_sd):
    """Bands at 0.5, 1 and 2 standard deviations."""
    out = []
    for k in (0.5, 1.0, 2.0):
        m = one_sd * k
        out.append({"sd": k, "move": round(m, 2),
                    "low": round(price - m, 2), "high": round(price + m, 2)})
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--price", type=float, required=True)
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--iv", type=float, help="implied volatility in percent, e.g. 16")
    src.add_argument("--vix", type=float, help="VIX level (30-day SPX implied volatility)")
    src.add_argument("--straddle", type=float, help="at-the-money straddle price")
    t = p.add_mutually_exclusive_group()
    t.add_argument("--days", type=float, help="days to expiry (default 1)")
    t.add_argument("--hours", type=float, help="hours left in today's regular session")
    p.add_argument("--basis", type=int, choices=(365, 252), default=365,
                   help="days per year; match it to how you count days")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)

    if a.straddle is not None:
        one_sd, how = move_from_straddle(a.straddle), "straddle %.2f / %.1f" % (a.straddle, STRADDLE_FACTOR)
    else:
        iv = a.iv if a.iv is not None else a.vix
        if a.hours is not None:
            days, basis = days_from_hours(a.hours), 252
            label = "%.2f h of %.1f h session, basis 252" % (a.hours, SESSION_HOURS)
        else:
            days, basis = (a.days if a.days is not None else 1.0), a.basis
            label = "%g day(s), basis %d" % (days, basis)
        one_sd = move_from_iv(a.price, iv, days, basis)
        how = "%s x %.2f%% x sqrt(%s)" % (a.price, iv, label)

    rows = ranges(a.price, one_sd)
    if a.json:
        print(json.dumps({"price": a.price, "method": how, "bands": rows}))
        return 0
    print("Expected move for %s  (%s)" % (a.price, how))
    for r in rows:
        print("  %3.1f SD  +/- %-9s %s - %s" % (r["sd"], r["move"], r["low"], r["high"]))
    print("A normal curve would keep price inside 1 SD about 68% of the time;"
          " real markets have more large moves than that. A range, not a forecast.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
