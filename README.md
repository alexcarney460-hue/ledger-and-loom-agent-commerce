# Ledger & Loom Portfolio — `222` Live `$0.005–$0.05` x402 v2 Micro-APIs & `450` Mainnet Endpoints (`444` Owned + `6` Security · `6` Remote MCP Servers)

[![x402scan](https://img.shields.io/badge/x402scan-466%20Live%20v2%20Endpoints-10b981)](https://www.x402scan.com/server/8f21c0d3-18da-4b03-812b-4a0ca14aad8d)
[![Live Micro-APIs](https://img.shields.io/badge/Live%20Micro--APIs-238%20(%240.005--%240.05)-112A24)](https://ledger-and-loom.vercel.app/.well-known/agent-catalog.json)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-112A24)](https://ledger-and-loom.vercel.app/openapi.json)
[![USDC Rails](https://img.shields.io/badge/USDC-Base%20eip155%3A8453-10b981)](https://ledger-and-loom.vercel.app/agent-apis/)

Live **Coinbase x402 v2 (`PAYMENT-REQUIRED` / `PAYMENT-SIGNATURE`)** pay-per-call micro-APIs across **Crypto/DEX/OHLCV/DeFi**, **Global Weather & NWS Severe Alerts**, **Zero-Key Multi-Source Search (HN/arXiv/Wiki/GitHub)**, **Web Security/CSP/OIDC/GraphQL**, and **6 Remote MCP Servers** (all 5 owned stores `100/100` Grade `A` across 13 live auditors + full SEP-1649 `7/3/3` static MCP Server Cards + `8/8` hardened security headers) across **466 live Base mainnet USDC endpoints** (`444` owned + `6` security · `222` live `$0.005–$0.05` micro-APIs — zero API keys, zero subscriptions, `< 2.2 KB` compact headers).

> **Interactive Live API Playground + `$0.99` Developer Starter Kit (Instant ZIP — Python MCP client + Node x402 decoder + 126-SKU JSON/CSV dataset):** [ledger-and-loom.vercel.app/agent-api/#live-playground](https://ledger-and-loom.vercel.app/agent-api/#live-playground)
> **Runnable `< 20`-Line Node & Python Auto-Upgrade Gist:** [gist.github.com/alexcarney460-hue/c3ef66afdacdee3187b4406cb5120efb](https://gist.github.com/alexcarney460-hue/c3ef66afdacdee3187b4406cb5120efb)

## 1. Highest-Demand Live Crypto/Orderbook/DeFi-Yield, Weather, Search & Security Micro-APIs (`$0.005–$0.05` Base USDC)

All **63 Ledger & Loom micro-APIs** are listed in one JSON fetch at `https://ledger-and-loom.vercel.app/.well-known/agent-catalog.json` and support free `/api/agent-sample/<sku>` previews returning a structured `paid_upgrade` contract:

| SKU | Price (Base USDC) | Live Capability | Free Sample (`paid_upgrade`) |
| --- | --- | --- | --- |
| `agent-api-054-live-crypto-orderbook-slippage-preflight` | `$0.005` | Live multi-venue L2 crypto orderbook bid/ask spread, top-10 depth & USD trade VWAP slippage preflight | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-054-live-crypto-orderbook-slippage-preflight?pair=BTC-USD&side=buy&usd_size=10000) |
| `agent-api-055-live-defi-yield-apy-pools-scanner` | `$0.008` | Live DeFiLlama 18,700+ yield pools scanner by token, chain, min TVL & stablecoin status | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-055-live-defi-yield-apy-pools-scanner?symbol=USDC&chain=Base&min_tvl=1000000) |
| `agent-api-049-live-dex-token-liquidity-rug-audit` | `$0.0149` | Live DexScreener Base/Solana/ETH DEX liquidity, volume, FDV, buy/sell ratio & rug-risk scanner | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-049-live-dex-token-liquidity-rug-audit?query=WETH%20USDC) |
| `agent-api-050-live-crypto-ohlcv-ta-signals` | `$0.0150` | Live Crypto multi-timeframe OHLCV + RSI-14, EMA-9/21/50, MACD, Bollinger, ATR, VWAP & Fear/Greed | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-050-live-crypto-ohlcv-ta-signals?symbol=BTC-USD&timeframe=1h) |
| `agent-api-051-live-defi-tvl-chain-flows-intel` | `$0.0151` | Live DeFiLlama chain TVL rankings, protocol breakdown & stablecoin liquidity dominance | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-051-live-defi-tvl-chain-flows-intel?chain=Base&protocol=aave) |
| `agent-api-052-live-weather-forecast-nws-alerts` | `$0.0152` | Live Global Weather, 7-day forecast (Open-Meteo) & active US NWS/NOAA severe alerts | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-052-live-weather-forecast-nws-alerts?city=Austin) |
| `agent-api-053-live-multi-source-web-research-search` | `$0.0153` | Live zero-API-key concurrent Hacker News, Wikipedia, arXiv & GitHub search digest | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-053-live-multi-source-web-research-search?q=x402%20base%20usdc) |
| `agent-api-009-url-security-headers` | `$0.0108` | Live HSTS/CSP/TLS security header grader (A–F) *(verified settled external USDC buyers)* | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-009-url-security-headers?url=https://example.com) |
| `agent-api-034-live-tls-cert-expiry-hsts-audit` | `$0.0134` | Live HTTPS HSTS preload + `crt.sh` CT cert expiry/SAN monitor | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-034-live-tls-cert-expiry-hsts-audit?url=https://example.com) |
| `agent-api-035-live-dmarc-spf-bimi-deliverability-audit` | `$0.0158` | Live Cloudflare DoH SPF, DMARC, BIMI & MX anti-spoofing audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-035-live-dmarc-spf-bimi-deliverability-audit?domain=cloudflare.com) |
| `agent-api-036-live-cors-preflight-security-audit` | `$0.0136` | Live CORS preflight Origin-reflection & wildcard+credentials audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-036-live-cors-preflight-security-audit?url=https://example.com) |
| `agent-api-037-live-subresource-integrity-script-audit` | `$0.0137` | Live third-party `<script>` / SRI (`integrity=`) & mixed-content audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-037-live-subresource-integrity-script-audit?url=https://example.com) |
| `agent-api-038-live-dnssec-caa-mx-security-audit` | `$0.0138` | Live Cloudflare DoH DNSSEC (`DS`/`DNSKEY`/`AD`), `CAA`, `MX` & `MTA-STS` transport audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-038-live-dnssec-caa-mx-security-audit?domain=cloudflare.com) |
| `agent-api-039-live-redirect-chain-tracker-audit` | `$0.0139` | Live SSRF-safe hop-by-hop redirect chain, downgrade & tracker/UTM leak audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-039-live-redirect-chain-tracker-audit?url=https://example.com) |
| `agent-api-040-live-http-caching-compression-audit` | `$0.0140` | Live SSRF-safe HTTP/CDN Cache-Control, ETag, Vary, Brotli/gzip & HTTP/3 QUIC audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-040-live-http-caching-compression-audit?url=https://example.com) |
| `agent-api-041-live-well-known-security-discovery-audit` | `$0.0141` | Live SSRF-safe `/.well-known/` security.txt, change-password, OIDC, host-meta & assetlinks audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-041-live-well-known-security-discovery-audit?url=https://example.com) |
| `agent-api-042-live-sitemap-robots-indexability-audit` | `$0.0142` | Live SSRF-safe `/robots.txt`, `/sitemap.xml`, canonical, hreflang & JSON-LD indexability audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-042-live-sitemap-robots-indexability-audit?url=https://example.com) |
| `agent-api-043-live-http-rate-limit-api-resilience-audit` | `$0.0143` | Live SSRF-safe HTTP `RateLimit`, `ETag`, `Vary`, observability & `OPTIONS`/CORS API resilience audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-043-live-http-rate-limit-api-resilience-audit?url=https://example.com) |
| `agent-api-044-live-webhook-endpoint-security-audit` | `$0.0144` | Live SSRF-safe API/webhook hardening, `Allow` surface, CORS reflection & auth-posture audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-044-live-webhook-endpoint-security-audit?url=https://example.com) |
| `agent-api-045-live-rss-atom-feed-extractor` | `$0.0145` | Live SSRF-safe RSS 2.0 / Atom 1.0 / JSON Feed 1.1 extractor & HTML feed auto-discoverer | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-045-live-rss-atom-feed-extractor?url=https://news.ycombinator.com/rss) |
| `agent-api-046-live-oidc-oauth-jwks-security-audit` | `$0.0146` | Live SSRF-safe OIDC / OAuth 2.1 / RFC 9728 Protected Resource & JWKS key-hygiene auditor | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-046-live-oidc-oauth-jwks-security-audit?url=https://accounts.google.com) |
| `agent-api-047-live-graphql-rest-api-fingerprint-audit` | `$0.0147` | Live SSRF-safe GraphQL introspection, server-banner leak, CORS & REST API hygiene auditor | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-047-live-graphql-rest-api-fingerprint-audit?url=https://ledger-and-loom.vercel.app/api/catalog) |
| `agent-api-048-live-csp-permissions-policy-audit` | `$0.0148` | Live SSRF-safe CSP directive AST, Permissions-Policy & browser isolation (COOP/CORP/HSTS) auditor | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-048-live-csp-permissions-policy-audit?url=https://ledger-and-loom.vercel.app/) |
| `agent-api-027-csp-policy-deep-audit` | `$0.0127` | Live CSP directive & XSS bypass auditor | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-027-csp-policy-deep-audit?url=https://example.com) |
| `agent-api-022-npm-package-supplychain-audit` | `$0.0126` | Live npm registry supply-chain trust & maintainer audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-022-npm-package-supplychain-audit?package=zod) |
| `agent-api-023-pypi-package-supplychain-audit` | `$0.0123` | Live PyPI package release freshness & license risk audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-023-pypi-package-supplychain-audit?package=httpx) |
| `agent-api-032-batch-domain-dns-email-posture` | `$0.0329` | Batch 5-domain concurrent DNS/SPF/DMARC/CAA posture audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-032-batch-domain-dns-email-posture?domains=cloudflare.com,github.com) |
| `agent-api-033-full-url-web-trust-scorecard` | `$0.0449` | Full URL web-trust scorecard (headers + CSP + redirects + robots/llms) | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-033-full-url-web-trust-scorecard?url=https://example.com) |

## 2. All 6 Live Origins (`450` Live `x402scan.com` Endpoints · `222` Live `$0.005–$0.05` Micro-APIs)

| Origin | Paid x402 Routes | Live Micro-APIs | 1-Fetch Catalog | Remote MCP |
| --- | --- | --- | --- | --- |
| **Ledger & Loom** (Orderbook Slippage, DeFi Yield APY, DEX/Crypto TA, DeFi TVL, Weather/NWS, Web Search & Security) | **`126`** | **`63`** | `https://ledger-and-loom.vercel.app/.well-known/agent-catalog.json` | `https://ledger-and-loom.vercel.app/api/mcp` |
| **Axiom Agent Academy** (Software EOL/LTS, Multi-Chain Token Price, Cloud/AI Infra Status, DexScreener Liquidity, EPSS CVE Exploit Probability, BGP/RPKI ROA Security, Weather/Solar/Wind Energy, DeFi Hacks/Exploits, DeFi Multi-Chain TVL, HN/Lobste.rs, Geo/Elevation/TZ, Crypto Global Dominance, BTC Mempool, Solana RPC/TPS, CrossRef DOI, Marine/Flood, DEX/Fees, EVM/ENS, Docker OCI, Wikipedia, Stablecoins, GHSA, FedReg, AQI/UV, Perp Funding, CISA KEV, GLEIF LEI, Holidays, FDA/Macro, DNS/OFAC/SEC/HF/OSV, 38 Skills & 4 Tracks) | **`214`** | **`114`** | `https://axiom-agent-academy.vercel.app/.well-known/agent-catalog.json` | `https://axiom-agent-academy.vercel.app/api/mcp` |
| **Bramble & Bark Co.** (openFDA Pet Recalls, Vet Toxicology, AAFCO Nutrition & Pet Gear) | **`42`** | **`21`** | `https://bramble-and-bark-co.vercel.app/.well-known/agent-catalog.json` | `https://bramble-and-bark-co.vercel.app/api/mcp` |
| **Hearth & Line Press** (ISBN/OpenLibrary, Publishing SEO, KDP Specs & Printable Books) | **`42`** | **`18`** | `https://hearthandlinepress.com/.well-known/agent-catalog.json` | `https://hearthandlinepress.com/api/mcp` |
| **Koma & Ink Manga** (Binary Image Header/CDN/OG/Palette Auditors & Indie Manga) | **`36`** | **`22`** | `https://komaandink.com/.well-known/agent-catalog.json` | `https://komaandink.com/api/mcp` |
| **Deadfall Security** (Strict-ZDR Prompt-Injection Firewall & Active-Defense Cyber AI) | **`6`** | — | `https://deadfallbench-portal.vercel.app/.well-known/x402` | `https://deadfallbench-portal.vercel.app/api/mcp` |

## 3. Auto-Upgrade Flow (`< 15` Lines, Zero Dependencies)

```js
const sample = await fetch("https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-009-url-security-headers?url=https://example.com").then(r => r.json());
const paidUrl = `${sample.paid_upgrade.endpoint}?url=https://example.com`;
const quote = await fetch(paidUrl); // HTTP 402 + compact <2.2KB PAYMENT-REQUIRED header
const accept = JSON.parse(atob(quote.headers.get("payment-required"))).accepts[0];
// Sign Base mainnet USDC (eip155:8453) EIP-3009 authorization for accept.amount -> retry with PAYMENT-SIGNATURE header
```

## License

MIT

### Latest Wave 75 Sub-Penny Feeds ($0.0093–$0.0096)
- `academy-api-087-live-huggingface-model-safetensors-audit` (`$0.0093`) — Live Hugging Face Hub safetensors parameter count, dtype breakdown, license & open-weight deployability audit
- `academy-api-088-live-arxiv-ai-paper-signal-extractor` (`$0.0094`) — Live arXiv Atom API paper metadata, authors, categories, PDF links & signal extraction with failover
- `academy-api-089-live-eth-base-rpc-gas-block-oracle` (`$0.0095`) — Live concurrent Base + Ethereum JSON-RPC block heights, finality lag, gwei gas price & USDC transfer ETH cost
- `academy-api-090-live-hackernews-tech-velocity-radar` (`$0.0096`) — Live Hacker News Algolia story velocity, points, comments & engineering topic trend radar

### Daily AI News & Newsletters
- **Pine Wire Daily AI Brief (Episodes + RSS):** https://pine-wire-ai.vercel.app/
- **Axiom Agent Systems Dispatch:** https://axiom-agent-academy.vercel.app/newsletter/
- **Ledger & Loom Zero-Subscription Brief:** https://ledger-and-loom.vercel.app/newsletter/
- **Axiom Remote MCP:** `v1.24.0` (`https://axiom-agent-academy.vercel.app/api/mcp`)

## Wave 76 New Financial, Treasury & Perps Micro-APIs (`$0.0081–$0.0084` Base USDC)

| SKU | Price (Base USDC) | Live Capability | Free Sample (`paid_upgrade`) |
| --- | --- | --- | --- |
| `agent-api-056-live-fx-treasury-cross-rate-oracle` | `$0.0081` | Live ECB/Frankfurter FX cross-rates with failover, inverse rates & invoice line math | [Sample](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-056-live-fx-treasury-cross-rate-oracle?base=USD&to=EUR,GBP,JPY&amount=1000) |
| `agent-api-057-live-perp-funding-rate-basis-scanner` | `$0.0082` | Live Hyperliquid & Kraken Futures perp funding rates, annualized carry APY & basis bps | [Sample](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-057-live-perp-funding-rate-basis-scanner?symbol=TOP) |
| `agent-api-058-live-sec-edgar-filings-radar` | `$0.0083` | Live SEC EDGAR company lookup, CIK/SIC & recent 10-K/10-Q/8-K/Form 4 archive URLs | [Sample](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-058-live-sec-edgar-filings-radar?ticker=AAPL&limit=5) |
| `agent-api-063-live-us-treasury-rates-macro-pulse` | `$0.0084` | Live US Treasury Bills/Notes/Bonds/TIPS/FRN rates, curve spread bps & macro regime | [Sample](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-063-live-us-treasury-rates-macro-pulse?security_type=ALL) |

### Wave 79 New Sub-Penny Web-Security & Trust APIs (`126` SKUs / `63` Micro-APIs / MCP `v1.13.0`)
- `agent-api-060-live-tls-hsts-preload-security-audit` (`$0.0051`)
- `agent-api-061-live-cookie-session-security-flags-audit` (`$0.0060`)
- `agent-api-062-live-spf-dmarc-bimi-email-trust-audit` (`$0.0065`)
- `agent-api-063-live-http-cache-cdn-waf-fingerprint-audit` (`$0.0075`)

## Wave 80 Live Web & OAuth Security Micro-APIs (`106` Live APIs · `206` Total Endpoints · MCP `v1.26.0`)

- `/api/x402/academy-api-103-live-csp-script-xss-posture-audit` (`$0.00515`) — Live CSP & XSS Script-Src Security Posture Audit
- `/api/x402/academy-api-104-live-subresource-integrity-mixed-content-audit` (`$0.00615`) — Live Subresource Integrity (SRI) & Mixed-Content Audit
- `/api/x402/academy-api-105-live-oauth-jwks-key-rotation-audit` (`$0.00715`) — Live OAuth/OIDC JWKS Key Rotation & Algorithm Audit
- `/api/x402/academy-api-106-live-webhook-endpoint-headers-redirect-audit` (`$0.00815`) — Live Webhook Endpoint Headers, Redirect & Rate-Limit Audit

## Wave 80 Live Weather, Air Quality & openFDA Veterinary Micro-APIs (`17` Live APIs · `38` Total Endpoints · MCP `v1.6.0`)

- `/api/x402/pet-api-014-live-pet-air-quality-smoke-walk-safety` (`$0.0051`) — Live Pet Air Quality & Smoke Walk Safety API (Open-Meteo AQI/PM2.5)
- `/api/x402/pet-api-015-live-pet-uv-sunburn-paw-shade-advisory` (`$0.0061`) — Live Pet UV Sunburn & Paw Shade Advisory API
- `/api/x402/pet-api-016-live-pet-fda-veterinary-drug-label-lookup` (`$0.0071`) — Live openFDA Veterinary Drug Adverse-Event Lookup API
- `/api/x402/pet-api-017-live-pet-cold-windchill-hypothermia-risk` (`$0.0081`) — Live Pet Cold Wind-Chill & Hypothermia Risk API

## Wave 81 Live Publishing, SEO, Manga & Asset Micro-APIs (`214` Live Micro-APIs · `436` Owned / `442` Across 6 x402 Manifests)

- **Hearth & Line Press (`38` SKUs · `14` Live Micro-APIs · MCP `v1.7.0`):** `press-api-011-live-jsonld-schema-org-rich-snippet-audit` (`$0.0051`), `press-api-012-live-sitemap-robots-crawlability-audit` (`$0.0061`), `press-api-013-live-openlibrary-author-bibliography-lookup` (`$0.0071`), `press-api-014-live-article-citation-readability-structure-audit` (`$0.0081`)
- **Koma & Ink Manga (`28` SKUs · `14` Live Micro-APIs · MCP `v1.6.0`):** `koma-api-011-live-manga-panel-aspect-bleed-print-audit` (`$0.0051`), `koma-api-012-live-favicon-manifest-app-icon-audit` (`$0.0061`), `koma-api-013-live-webfont-typography-loading-audit` (`$0.0071`), `koma-api-014-live-jikan-manga-trends-serialization-lookup` (`$0.0081`)

## Wave 82 Live Protocol Audit & Veterinary Safety Micro-APIs (`222` Live Micro-APIs · `444` Owned / `450` Across 6 x402 Manifests)

- **Axiom Agent Academy (`210` SKUs · `110` Live Micro-APIs · MCP `v1.27.0`):** `academy-api-107-live-x402-manifest-bazaar-conformance-audit` (`$0.00525`), `academy-api-108-live-mcp-endpoint-protocol-handshake-audit` (`$0.00625`), `academy-api-109-live-llms-txt-agent-card-discoverability-audit` (`$0.00725`), `academy-api-110-live-openapi-spec-ref-security-lint-audit` (`$0.00825`)
- **Bramble & Bark Co. (`42` SKUs · `21` Live Micro-APIs · MCP `v1.7.0`):** `pet-api-018-live-openfda-pet-recall-state-distribution` (`$0.0052`), `pet-api-019-live-pet-product-brand-recall-barcode-cross-check` (`$0.0062`), `pet-api-020-live-openfda-vet-drug-species-outcome-profile` (`$0.0072`), `pet-api-021-live-pet-travel-air-temp-humidity-cargo-safety` (`$0.0082`)

### Wave 83 Expansion (+8 Sub-Penny Live Micro-APIs · 2026-12-29 · 458 Paid Endpoints / 238 Live Micro-APIs)

**Koma & Ink Manga (`32` SKUs · `18` live micro-APIs · MCP & OpenAPI `v1.7.0`):**
- `GET https://komaandink.com/api/x402/koma-api-015-live-responsive-srcset-picture-image-audit?url=https://komaandink.com/` — **$0.0053 Base USDC** (`5300` micro-USDC) · Live `<img>`/`<picture>`/`srcset`/`sizes`/`loading="lazy"`/CLS audit
- `GET https://komaandink.com/api/x402/koma-api-016-live-og-twitter-card-social-preview-audit?url=https://komaandink.com/` — **$0.0063 Base USDC** (`6300` micro-USDC) · Live OpenGraph & Twitter Card metadata + `og:image` header probe
- `GET https://komaandink.com/api/x402/koma-api-017-live-css-design-tokens-darkmode-contrast-audit?url=https://komaandink.com/` — **$0.0073 Base USDC** (`7300` micro-USDC) · Live CSS `--*` design tokens, `color-scheme` dark-mode & WCAG contrast audit
- `GET https://komaandink.com/api/x402/koma-api-018-live-manga-character-studio-crossref-lookup?q=Berserk` — **$0.0083 Base USDC** (`8300` micro-USDC) · Live Jikan v4 + AniList GraphQL manga volumes, authors, genres & score cross-ref

**Hearth & Line Press (`42` SKUs · `18` live micro-APIs · MCP & OpenAPI `v1.8.0`):**
- `GET https://hearthandlinepress.com/api/x402/press-api-015-live-canonical-hreflang-indexability-audit?url=https://hearthandlinepress.com/` — **$0.0053 Base USDC** (`5300` micro-USDC) · Live `rel=canonical`, HTTP `Link`, `hreflang`/`x-default` & robots indexability audit
- `GET https://hearthandlinepress.com/api/x402/press-api-016-live-editorial-internal-outbound-link-audit?url=https://hearthandlinepress.com/` — **$0.0063 Base USDC** (`6300` micro-USDC) · Live internal/external link ratios, `rel=noopener/nofollow` & anchor hygiene audit
- `GET https://hearthandlinepress.com/api/x402/press-api-017-live-arxiv-preprint-citation-metadata-audit?id=2401.00001` — **$0.0073 Base USDC** (`7300` micro-USDC) · Live arXiv Atom API citation metadata, authors, categories, PDF/DOI & BibTeX generator
- `GET https://hearthandlinepress.com/api/x402/press-api-018-live-openlibrary-subject-reading-list-lookup?subject=botanical_illustration&limit=5` — **$0.0083 Base USDC** (`8300` micro-USDC) · Live Open Library subject work count & curated reading-list lookup

### Wave 84 Expansion (+8 Sub-Penny Live Micro-APIs · 2026-12-29 · 466 Paid Endpoints / 238 Live Micro-APIs)

**Axiom Agent Academy (`214` SKUs · `114` live micro-APIs · `74` presets · MCP & OpenAPI `v1.28.0`):**
- `GET https://axiom-agent-academy.vercel.app/api/x402/academy-api-111-live-ai-plugin-wellknown-manifest-audit?url=https://axiom-agent-academy.vercel.app/` — **$0.00535 Base USDC** (`5350` micro-USDC) · Live `/.well-known/ai-plugin.json`, `agent-commerce.json`, `security.txt` & `host-meta` audit
- `GET https://axiom-agent-academy.vercel.app/api/x402/academy-api-112-live-http-security-permissions-policy-audit?url=https://axiom-agent-academy.vercel.app/` — **$0.00635 Base USDC** (`6350` micro-USDC) · Live `Permissions-Policy`, `COOP`, `COEP`, `CORP` & `Referrer-Policy` isolation audit
- `GET https://axiom-agent-academy.vercel.app/api/x402/academy-api-113-live-pypi-npm-license-sbom-provenance-audit?ecosystem=npm&pkg=zod` — **$0.00735 Base USDC** (`7350` micro-USDC) · Live npm & PyPI SPDX license, copyleft & SBOM provenance audit
- `GET https://axiom-agent-academy.vercel.app/api/x402/academy-api-114-live-github-release-changelog-freshness-audit?repo=modelcontextprotocol/specification` — **$0.00835 Base USDC** (`8350` micro-USDC) · Live GitHub REST latest release tag, age & maintenance freshness audit

**Koma & Ink Manga (`36` SKUs · `22` live micro-APIs · MCP & OpenAPI `v1.8.0`):**
- `GET https://komaandink.com/api/x402/koma-api-019-live-svg-accessibility-viewbox-sanitizer-audit?url=https://komaandink.com/` — **$0.0054 Base USDC** (`5400` micro-USDC) · Live SVG `viewBox` bounds, ARIA accessibility & script sanitizer audit
- `GET https://komaandink.com/api/x402/koma-api-020-live-video-media-embed-codec-headers-audit?url=https://pine-wire-ai.vercel.app/videos/` — **$0.0064 Base USDC** (`6400` micro-USDC) · Live HTML5 `<video>` embed attributes, `Content-Type` & `Accept-Ranges` streaming audit
- `GET https://komaandink.com/api/x402/koma-api-021-live-anilist-season-airing-schedule-lookup?season=WINTER&year=2026` — **$0.0074 Base USDC** (`7400` micro-USDC) · Live AniList GraphQL + Jikan v4 seasonal airing schedule lookup
- `GET https://komaandink.com/api/x402/koma-api-022-live-print-color-contrast-typography-ratio-audit?url=https://komaandink.com/` — **$0.0084 Base USDC** (`8400` micro-USDC) · Live heading hierarchy, line-height ratio, `@media print` & contrast craft audit
