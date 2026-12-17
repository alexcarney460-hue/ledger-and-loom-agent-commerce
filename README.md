# Ledger & Loom — x402 v2 Agent Commerce SDK & 95 Live Mainnet Endpoints (Base USDC + MCP)

[![x402scan](https://img.shields.io/badge/x402scan-95%20Live%20v2%20Endpoints-10b981)](https://www.x402scan.com/server/ledger-and-loom.vercel.app)
[![Official MCP Registry](https://img.shields.io/badge/MCP%20Registry-Active-2563eb)](https://registry.modelcontextprotocol.io/v0.1/servers?search=hearthandlinepress)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-112A24)](https://ledger-and-loom.vercel.app/openapi.json)
[![USDC Rails](https://img.shields.io/badge/USDC-Base%20%7C%20Arbitrum%20%7C%20Ethereum-10b981)](https://ledger-and-loom.vercel.app/agent-api/)

Zero-dependency Python clients and live **Coinbase x402 v2 (`PAYMENT-REQUIRED` / `PAYMENT-SIGNATURE`)** endpoint verifiers across **95 live mainnet endpoints** (`0` x402scan warnings) and **3 Glama Grade A Remote MCP Servers**:

| Origin | Live x402 v2 Endpoints | Price Range | Discovery / MCP |
| --- | --- | --- | --- |
| **Deadfall Security** (Active-Defense Prompt-Injection Firewall) | `6` endpoints | **`$0.05` – `$25.00`** | `https://deadfallbench-portal.vercel.app/.well-known/x402` |
| **Ledger & Loom Superstore** (57 SKUs: US/CA Dropship + Offline Software + Financial OS) | `57` endpoints | **`$0.99` – `$349.00`** | `https://ledger-and-loom.vercel.app/api/mcp` |
| **Hearth & Line Press** (21 Printable 300 DPI Coloring Books & Planners) | `21` endpoints | **`$6.99` – `$49.99`** | `https://hearthandlinepress.com/api/mcp` |
| **Koma & Ink Manga** (11 Original Indie Manga & Creator Kits) | `11` endpoints | **`$7.99` – `$44.99`** | `https://komaandink.com/api/mcp` |

## 1. Verify Live x402 v2 Headers in 3 Seconds (Zero Wallet Needed)

```bash
python3 x402_v2_verify.py
```

Or curl the lowest-cost live Base mainnet endpoints directly:

```bash
# $0.05 Deadfall Security prompt-injection scan
curl -sS -i https://deadfallbench-portal.vercel.app/api/x402/screen-prompt

# $0.99 Agent Commerce Starter Kit (Python MCP + Node x402 decoder + 89-SKU catalog)
curl -sS -i https://ledger-and-loom.vercel.app/api/x402/soft-009-agent-commerce-starter-kit
```

- **x402 v2 Settlement:** Gasless EIP-3009 `PAYMENT-SIGNATURE` via `https://facilitator.payai.network` on Base mainnet (`eip155:8453`), plus direct on-chain USDC & Stripe Checkout.
- **Try the $0.99 Starter Kit (Stripe or Base USDC):** https://ledger-and-loom.vercel.app/software/soft-009-agent-commerce-starter-kit/

## 2. Live 100% Offline Browser CSV Anomaly Scrubber (0 Bytes Uploaded)

Need to catch hidden duplicate invoice rows in CSV exports without uploading sensitive client spreadsheets to the cloud?
- **Try the free offline browser scrubber right now:** https://ledger-and-loom.vercel.app/software/soft-005-csv-excel-cleaner-studio/#csv-live-demo
- **Full desktop CLI + local SQLite SQL console (`DataScrub Pro`, $34 one-time):** https://ledger-and-loom.vercel.app/software/soft-005-csv-excel-cleaner-studio/

## 3. Connect Any Remote MCP Client (`mcp.json`)

```json
{
  "mcpServers": {
    "ledger-and-loom": {
      "type": "http",
      "url": "https://ledger-and-loom.vercel.app/api/mcp/"
    }
  }
}
```

Available MCP tools: `search_catalog`, `get_agent_quote`, `get_x402_payment_terms`, `verify_usdc_settlement`, and `list_portfolio_stores`.

## 4. Python Catalog & Quote Quickstart

```bash
python3 client.py "sunset"
```

## License

MIT
