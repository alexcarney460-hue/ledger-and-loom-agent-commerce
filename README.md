# Ledger & Loom — Agent-First Commerce SDK & 38-SKU Superstore

> **Christmas & 2027 Gift Sale (25% OFF):** Use code **`LAUNCH25`** at [ledger-and-loom.vercel.app](https://ledger-and-loom.vercel.app/bundles/) for **25% OFF** all 38 SKUs (7 instant zero-subscription offline apps, 8 zero-macro 2027 Financial OS workbooks & 18 US/CA holiday gift kits) — Stripe & Base USDC.

> **Launch Special:** Humans checking out via Stripe can use code **`LAUNCH25`** for **25% OFF** all 38 SKUs (18 US/CA dropship kits, 7 zero-subscription offline software apps, and 13 Financial OS/vaults).

[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-112A24)](https://ledger-and-loom.vercel.app/openapi.json)
[![Agent Commerce v1](https://img.shields.io/badge/Protocol-agent--commerce%2Fv1-B88A44)](https://ledger-and-loom.vercel.app/.well-known/agent-commerce.json)
[![USDC Rails](https://img.shields.io/badge/USDC-Base%20%7C%20Arbitrum%20%7C%20Ethereum-10b981)](https://ledger-and-loom.vercel.app/agent-api/)

Open-source Python & Node.js client examples for discovering, quoting, and purchasing from the **[Ledger & Loom Agent-First Superstore](https://ledger-and-loom.vercel.app/)** — built specifically for autonomous AI purchasing agents (OpenAI Operator, Gemini, Perplexity, MCP tools, USDC wallets) and everyday human operators.

## What You & Your Agents Can Buy (38 Live SKUs · Zero Subscriptions)

### 1. 18 Physical US/CA Dropship & Hybrid Kits (`$68`–`$349`)
- **Pantry & Wellness:** [Operator Focus Coffee 4-Bag Case ($98)](https://ledger-and-loom.vercel.app/supply/drop-001-operator-coffee-case/) · [Ceremonial Matcha 4-Tin Case ($79)](https://ledger-and-loom.vercel.app/supply/drop-007-organic-matcha-tea-case/) · [Zero-Sugar 90-Stick Electrolyte Case ($68)](https://ledger-and-loom.vercel.app/supply/drop-008-electrolyte-hydration-case/) · [Deep-Sleep Silk & Magnesium Kit ($109)](https://ledger-and-loom.vercel.app/supply/drop-014-sleep-recovery-kit/) · [Home Gym Cork Mobility Kit ($134)](https://ledger-and-loom.vercel.app/supply/drop-015-home-gym-mobility-kit/)
- **Home & Pet Refills:** [Eco Bamboo Paper & Home Refill Crate ($89)](https://ledger-and-loom.vercel.app/supply/drop-009-home-paper-clean-essentials/) · [Single-Ingredient Dog Treats + 360 Waste Bags Box ($74)](https://ledger-and-loom.vercel.app/supply/drop-010-pet-care-treat-supply-box/)
- **Tech & Travel Hardware:** [140W GaN USB-C Travel Power Kit ($129)](https://ledger-and-loom.vercel.app/supply/drop-011-gan-charging-travel-kit/) · [CNC Aluminum Riser + Mech Keyboard + LED Call Bar ($149)](https://ledger-and-loom.vercel.app/supply/drop-012-ergonomic-laptop-workstation/) · [Executive Carry-On Compression & TSA Kit ($159)](https://ledger-and-loom.vercel.app/supply/drop-013-carryon-travel-kit/)
- **Workspace, Shipping & Gifting:** [6,000-Label Thermal Shipping Restock Case ($119)](https://ledger-and-loom.vercel.app/supply/drop-002-thermal-label-case/) · [250 Poly Mailers + 50 Kraft Boxes Pack ($114)](https://ledger-and-loom.vercel.app/supply/drop-017-shipping-mailers-packaging-crate/) · [Founder Deep-Work Desk Kit ($139)](https://ledger-and-loom.vercel.app/supply/drop-003-deep-work-desk-kit/) · [Executive Client & New-Hire Gift Box ($169)](https://ledger-and-loom.vercel.app/supply/drop-004-client-onboarding-gift-box/) · [VIP Remote-Hire Supercrate ($349 — Physical + All 15 Digital Suites)](https://ledger-and-loom.vercel.app/supply/drop-018-vip-team-onboarding-supercrate/)

### 2. 7 Real Offline Standalone Software Suites (`$24`–`$49` | All 7 Pack `$149`)
Zero-cloud, zero-subscription Python 3 / Node.js local desktop & CLI apps (macOS, Windows, Linux):
- **[LedgerPDF Studio ($29)](https://ledger-and-loom.vercel.app/software/soft-001-local-pdf-toolkit/)** — Local PDF merge, split, watermark & text-to-PDF
- **[ReceiptVault & Invoice Pro ($39)](https://ledger-and-loom.vercel.app/software/soft-002-invoice-receipt-ocr-hub/)** — Offline Decimal invoicing, Schedule C ledger & QBO/Xero CSV export
- **[DeepClock ($24)](https://ledger-and-loom.vercel.app/software/soft-003-focus-time-blocker-app/)** — Offline focus timer & billable client timesheets
- **[KeyForge Vault ($34)](https://ledger-and-loom.vercel.app/software/soft-004-local-password-env-vault/)** — Zero-cloud PBKDF2-HMAC-SHA256 encrypted password, TOTP 2FA & `.env` runner
- **[DataScrub Pro ($34)](https://ledger-and-loom.vercel.app/software/soft-005-csv-excel-cleaner-studio/)** — Offline CSV deduplicator & read-only SQLite query console
- **[AgentSpend Guard SDK ($49)](https://ledger-and-loom.vercel.app/software/soft-006-agent-budget-guard-sdk/)** — Python + Node AI agent budget caps, domain allowlists & SHA-256 audit ledger
- **[FolioMD ($29)](https://ledger-and-loom.vercel.app/software/soft-007-markdown-knowledge-desk/)** — Local Markdown wiki, `[[wikilinks]]`, SQLite FTS5 search & static publisher

### 3. Machine-Readable Agent Discovery & Live API
```bash
# Discover all 38 SKUs (supports ?department=, ?q=, ?type=, ?max_price=, ?shipping_required=)
curl -s "https://ledger-and-loom.vercel.app/api/catalog/?department=tech-travel" | jq .

# Request a deterministic US/CA shipping + Stripe / Base USDC quote
curl -s -X POST "https://ledger-and-loom.vercel.app/api/agent-quote/" \
  -H "Content-Type: application/json" \
  -d '{"sku":"drop-011-gan-charging-travel-kit","quantity":1,"shipping_address":{"name":"Alex Rivera","line1":"548 Market St","city":"San Francisco","state":"CA","postal_code":"94104","country":"US"}}' | jq .
```

- **Agent Manifest:** https://ledger-and-loom.vercel.app/.well-known/agent-commerce.json
- **OpenAPI 3.1 Spec:** https://ledger-and-loom.vercel.app/openapi.json
- **LLMs Index:** https://ledger-and-loom.vercel.app/llms.txt
- **Free Browser Financial Calculators:** https://ledger-and-loom.vercel.app/tools/
- **Sister Studios:** [Koma & Ink Indie Manga](https://komaandink.com/) · [Hearth & Line Press](https://hearthandlinepress.com/)
