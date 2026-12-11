#!/usr/bin/env python3
"""Minimal zero-dependency Python client for the Ledger & Loom Agent Commerce Protocol v1."""
from __future__ import annotations
import json, sys, urllib.parse, urllib.request

BASE = "https://ledger-and-loom.vercel.app"

def list_catalog(**filters) -> dict:
    qs = urllib.parse.urlencode({k: v for k, v in filters.items() if v is not None})
    url = f"{BASE}/api/catalog/" + (f"?{qs}" if qs else "")
    with urllib.request.urlopen(url, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

def request_quote(sku: str, quantity: int = 1, shipping_address: dict | None = None) -> dict:
    payload = {"sku": sku, "quantity": quantity, "payment_method": "both"}
    if shipping_address:
        payload["shipping_address"] = shipping_address
    req = urllib.request.Request(
        f"{BASE}/api/agent-quote/",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as r:
        return json.loads(r.read().decode("utf-8"))

if __name__ == "__main__":
    q = sys.argv[1] if len(sys.argv) > 1 else None
    cat = list_catalog(q=q)
    print(f"Found {cat['count']} SKUs on {BASE}:")
    for s in cat["skus"][:10]:
        print(f"  - {s['sku']} | ${s['price_usd']:.2f} (USDC {s['usdc_exact']}) | {s['product_url']}")
