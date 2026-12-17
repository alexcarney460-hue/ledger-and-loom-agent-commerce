# Ledger & Loom + Bramble & Bark — x402 v2 Agent Micro-APIs ($0.01+) & 149 Live Mainnet Endpoints (Base USDC + MCP)

[![x402scan](https://img.shields.io/badge/x402scan-149%20Live%20v2%20Endpoints-10b981)](https://www.x402scan.com/server/8f21c0d3-18da-4b03-812b-4a0ca14aad8d)
[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-4%2F4%20Stores%20Active-2563eb)](https://registry.modelcontextprotocol.io/v0.1/servers?search=hearthandlinepress)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-112A24)](https://ledger-and-loom.vercel.app/openapi.json)
[![USDC Rails](https://img.shields.io/badge/USDC-Base%20%7C%20Arbitrum%20%7C%20Ethereum-10b981)](https://ledger-and-loom.vercel.app/agent-apis/)

Zero-dependency Python clients and live **Coinbase x402 v2 (`PAYMENT-REQUIRED` / `PAYMENT-SIGNATURE`)** pay-per-call micro-APIs and digital/physical commerce across **149 live Base mainnet endpoints on `x402scan.com`** and **5 Remote MCP Servers** (starting at **$0.01 USDC per call**, zero API keys, zero subscriptions).

## 1. 15 Pay-Per-Call Agent Micro-APIs ($0.01–$0.02 Base USDC · Zero API Keys)

Browse Ledger & Loom's 12 live routes at **[ledger-and-loom.vercel.app/agent-apis/](https://ledger-and-loom.vercel.app/agent-apis/)** and Bramble & Bark's 3 Veterinary/Pet Care routes at **[bramble-and-bark-co.vercel.app/pet-apis/](https://bramble-and-bark-co.vercel.app/pet-apis/)**:

| Origin | Endpoint | Price (Base USDC) | Category | Free Sample Route |
| --- | --- | --- | --- | --- |
| Ledger & Loom | `/api/x402/agent-api-001-url-to-markdown` | `$0.0101` | `data.web` — SSRF-safe URL -> clean LLM Markdown + OG/JSON-LD | [`/api/agent-sample/agent-api-001-url-to-markdown`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-001-url-to-markdown) |
| Ledger & Loom | `/api/x402/agent-api-002-domain-dns-email-intel` | `$0.0102` | `data.domains` — Live Cloudflare DoH A/MX/TXT/SPF/DMARC + auth score | [`/api/agent-sample/agent-api-002-domain-dns-email-intel`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-002-domain-dns-email-intel) |
| Ledger & Loom | `/api/x402/agent-api-003-crypto-spot-oracle` | `$0.0103` | `data.crypto` — Live BTC/ETH/SOL/USDC/LINK/ARB/OP spot prices | [`/api/agent-sample/agent-api-003-crypto-spot-oracle`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-003-crypto-spot-oracle) |
| Ledger & Loom | `/api/x402/agent-api-004-base-eth-gas-oracle` | `$0.0104` | `data.crypto` — Live Base & Ethereum EIP-1559 gas oracle (gwei) | [`/api/agent-sample/agent-api-004-base-eth-gas-oracle`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-004-base-eth-gas-oracle) |
| Ledger & Loom | `/api/x402/agent-api-005-stablecoin-peg-monitor` | `$0.0105` | `data.crypto` — Live USDC/USDT/DAI/EURC peg bps health monitor | [`/api/agent-sample/agent-api-005-stablecoin-peg-monitor`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-005-stablecoin-peg-monitor) |
| Ledger & Loom | `/api/x402/agent-api-006-live-fx-rates` | `$0.0106` | `data.fx` — Live ECB FX rates & conversion (9 currencies) | [`/api/agent-sample/agent-api-006-live-fx-rates`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-006-live-fx-rates) |
| Ledger & Loom | `/api/x402/agent-api-007-csv-invoice-scrubber` | `$0.0107` | `compute.tools` — RFC-4180 CSV duplicate-invoice catcher (exact cents) | [`/api/agent-sample/agent-api-007-csv-invoice-scrubber`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-007-csv-invoice-scrubber) |
| Ledger & Loom | `/api/x402/agent-api-008-prompt-injection-guard` | `$0.0201` | `data.security` — Deterministic injection & stealth-Unicode firewall | [`/api/agent-sample/agent-api-008-prompt-injection-guard`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-008-prompt-injection-guard) |
| Ledger & Loom | `/api/x402/agent-api-009-url-security-headers` | `$0.0108` | `tools.verification` — SSRF-safe HSTS/CSP/TLS header grader (A–F) | [`/api/agent-sample/agent-api-009-url-security-headers`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-009-url-security-headers) |
| Ledger & Loom | `/api/x402/agent-api-010-base-wallet-usdc-balance` | `$0.0109` | `data.onchain` — Live Base RPC ETH, USDC balanceOf & nonce | [`/api/agent-sample/agent-api-010-base-wallet-usdc-balance`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-010-base-wallet-usdc-balance) |
| Ledger & Loom | `/api/x402/agent-api-011-sec-edgar-company-lookup` | `$0.0202` | `data.finance` — Live SEC EDGAR CIK, SIC & recent 10-K/10-Q/8-K | [`/api/agent-sample/agent-api-011-sec-edgar-company-lookup`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-011-sec-edgar-company-lookup) |
| Ledger & Loom | `/api/x402/agent-api-012-saas-unit-economics` | `$0.0110` | `Finance` — Exact Burn Multiple, LTV:CAC, Break-Even ROAS & Dim-Weight | [`/api/agent-sample/agent-api-012-saas-unit-economics`](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-012-saas-unit-economics) |
| Bramble & Bark | `/api/x402/pet-api-001-toxic-food-plant-checker` | `$0.0101` | `data.health` — 201-entry Dog & Cat Toxic Food/Plant/OTC Med Checker | [`/api/agent-sample/pet-api-001-toxic-food-plant-checker`](https://bramble-and-bark-co.vercel.app/api/agent-sample/pet-api-001-toxic-food-plant-checker) |
| Bramble & Bark | `/api/x402/pet-api-002-daily-calorie-portion-calc` | `$0.0102` | `compute.tools` — Exact Veterinary RER/MER Calorie & Cup/Gram Calculator | [`/api/agent-sample/pet-api-002-daily-calorie-portion-calc`](https://bramble-and-bark-co.vercel.app/api/agent-sample/pet-api-002-daily-calorie-portion-calc) |
| Bramble & Bark | `/api/x402/pet-api-003-breed-care-travel-profile` | `$0.0103` | `data.lifestyle` — 55-Breed Care, Coat, Exercise & Airline Carrier Fit API | [`/api/agent-sample/pet-api-003-breed-care-travel-profile`](https://bramble-and-bark-co.vercel.app/api/agent-sample/pet-api-003-breed-care-travel-profile) |

## 2. Portfolio Origins (149 Live `x402scan.com` Endpoints Across 5 Origins)

| Origin | Live `x402scan` Endpoints | Price Range | Remote MCP |
| --- | --- | --- | --- |
| **Ledger & Loom Superstore** (12 Agent APIs + 14 Offline Software + 36 US/CA Dropship + 13 Finance/Vaults) | [`75` endpoints](https://www.x402scan.com/server/8f21c0d3-18da-4b03-812b-4a0ca14aad8d) | **`$0.0101` – `$349.00`** | `https://ledger-and-loom.vercel.app/api/mcp` |
| **Bramble & Bark Co.** (Luxury Pet Superstore: 16 US/CA Pet Essentials + 5 Care Guides + 3 Pet Agent APIs) | [`24` endpoints](https://www.x402scan.com/server/9099a5c0-130e-4b87-86c8-452a357aff1e) | **`$0.0101` – `$139.00`** | `https://bramble-and-bark-co.vercel.app/api/mcp` |
| **Hearth & Line Press** (24 Printable 300 DPI Coloring Books, `$2.99–$4.99` Glow Mini-Packs & 2027 Planners) | [`24` endpoints](https://www.x402scan.com/server/2cb75eb9-926c-4e72-9bb2-a58c6c807910) | **`$2.99` – `$49.99`** | `https://hearthandlinepress.com/api/mcp` |
| **Koma & Ink Manga** (14 Indie Manga Volumes, 4K Wallpaper & Screentone Packs) | [`14` endpoints](https://www.x402scan.com/server/9a2c9fa8-4b63-405d-ae2c-2f5127f41fd0) | **`$2.99` – `$44.99`** | `https://komaandink.com/api/mcp` |
| **Deadfall Security** (Strict-ZDR Active-Defense Cyber AI) | [`12` endpoints](https://www.x402scan.com/server/b6dbc3d1-a39b-42d9-93c2-ab9c481af645) | **`$0.05` – `$25.00`** | `https://deadfallbench-portal.vercel.app/api/mcp` |

## 3. Verify Live x402 v2 Endpoints in 3 Seconds

```bash
python3 x402_v2_verify.py
```

## License

MIT
