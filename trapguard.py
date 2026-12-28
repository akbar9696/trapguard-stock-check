#!/usr/bin/env python3
"""TrapGuard Stock Check — built on keldrin's free API (Builder Campaign 01).
Warns retail buyers when a tokenized stock on Base is a trap:
fake identity, stale NAV, or DEX price far above official NAV.
No token purchase. Not investment advice."""
import json, sys, urllib.request

CLIENT = "trapguard-stock-check"
BASE = "https://usekeldrin.co/v1/assets"

def check(ticker):
    req = urllib.request.Request(f"{BASE}/{ticker}/check",
                                 headers={"x-keldrin-client": CLIENT})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["data"]

def verdict(d):
    traps = []
    for c in d.get("checks", []):
        if c["result"] == "fail":
            traps.append(f"FAIL {c['id']}: {c['detail']}")
        elif c["result"] == "review":
            traps.append(f"REVIEW {c['id']}: {c['detail']}")
        elif c["result"] == "unknown":
            traps.append(f"UNKNOWN {c['id']}: could not verify — treat as risk")
    if any(t.startswith("FAIL") for t in traps):
        return "TRAP — do not touch", traps
    if traps:
        return "CAUTION — check before buying", traps
    return "CLEAN — all checks passed", traps

if __name__ == "__main__":
    for t in (sys.argv[1:] or ["NVDAc"]):
        d = check(t)
        v, traps = verdict(d)
        print(f"{d['symbol']}: {v}  (status={d['status']}, "
              f"pass={d['counts']['pass']} fail={d['counts']['fail']} "
              f"review={d['counts']['review']} unknown={d['counts']['unknown']})")
        for x in traps:
            print("  -", x)
