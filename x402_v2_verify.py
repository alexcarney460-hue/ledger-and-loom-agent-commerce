#!/usr/bin/env python3
"""Zero-dependency Python 3 verifier for Coinbase x402 v2 (PAYMENT-REQUIRED) live endpoints across all 5 origins."""
from __future__ import annotations

import base64
import json
import sys
import urllib.error
import urllib.request

DEFAULT_ENDPOINTS = [
    ("Ledger & Loom ($0.0101 URL-to-Markdown)", "https://ledger-and-loom.vercel.app/api/x402/agent-api-001-url-to-markdown"),
    ("Ledger & Loom ($0.0103 Live Crypto Spot Oracle)", "https://ledger-and-loom.vercel.app/api/x402/agent-api-003-crypto-spot-oracle"),
    ("Ledger & Loom ($0.0104 Base & ETH Gas Oracle)", "https://ledger-and-loom.vercel.app/api/x402/agent-api-004-base-eth-gas-oracle"),
    ("Ledger & Loom ($0.0107 CSV Invoice Anomaly Scrubber)", "https://ledger-and-loom.vercel.app/api/x402/agent-api-007-csv-invoice-scrubber"),
    ("Ledger & Loom ($0.0201 Prompt-Injection Guard)", "https://ledger-and-loom.vercel.app/api/x402/agent-api-008-prompt-injection-guard"),
    ("Bramble & Bark ($0.0101 Pet Toxic Food & Plant Checker)", "https://bramble-and-bark-co.vercel.app/api/x402/pet-api-001-toxic-food-plant-checker"),
    ("Bramble & Bark ($0.0102 Daily Calorie & Portion Calculator)", "https://bramble-and-bark-co.vercel.app/api/x402/pet-api-002-daily-calorie-portion-calc"),
    ("Bramble & Bark ($0.0103 Breed Care & Airline Travel Profile)", "https://bramble-and-bark-co.vercel.app/api/x402/pet-api-003-breed-care-travel-profile"),
    ("Deadfall Security ($0.05 Strict-ZDR Firewall)", "https://deadfallbench-portal.vercel.app/api/x402/screen-prompt"),
    ("Ledger & Loom ($0.99 Agent Commerce Starter Kit)", "https://ledger-and-loom.vercel.app/api/x402/soft-009-agent-commerce-starter-kit"),
    ("Koma & Ink ($2.99 1AM Lantern 4K Wallpaper Pack)", "https://komaandink.com/api/x402/comic-004-1am-lantern-wallpaper-pack"),
    ("Hearth & Line Press ($2.99 Window Glow Coloring Mini-Pack)", "https://hearthandlinepress.com/api/x402/book-010-window-glow-mini-sampler"),
    ("Hearth & Line Press ($6.99 Cozy Corner Bookshop)", "https://hearthandlinepress.com/api/x402/book-009-cozy-corner-bookshop"),
]


def inspect_x402_v2(url: str) -> dict:
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": "x402-v2-verify/1.1"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return {"url": url, "status": r.status, "error": "Expected HTTP 402"}
    except urllib.error.HTTPError as exc:
        if exc.code != 402:
            return {"url": url, "status": exc.code, "error": f"Unexpected HTTP {exc.code}"}
        hdr = exc.headers.get("PAYMENT-REQUIRED") or exc.headers.get("payment-required") or ""
        decoded = json.loads(base64.b64decode(hdr).decode("utf-8")) if hdr else json.loads(exc.read().decode("utf-8"))
        accepts = decoded.get("accepts") or []
        first = accepts[0] if accepts else {}
        return {
            "url": url,
            "status": 402,
            "x402Version": decoded.get("x402Version"),
            "network": first.get("network"),
            "amount_micro_usdc": first.get("amount") or first.get("maxAmountRequired"),
            "payTo": first.get("payTo"),
            "header_present": bool(hdr),
        }


def main() -> int:
    targets = [(u, u) for u in sys.argv[1:]] if len(sys.argv) > 1 else DEFAULT_ENDPOINTS
    ok = True
    for label, url in targets:
        res = inspect_x402_v2(url)
        valid = res.get("status") == 402 and res.get("x402Version") == 2 and res.get("header_present")
        ok = ok and valid
        print(f"[{'PASS' if valid else 'FAIL'}] {label} -> {res.get('amount_micro_usdc')} uUSDC")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
