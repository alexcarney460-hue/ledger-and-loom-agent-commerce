# Ledger & Loom Portfolio — `110` Live `$0.01–$0.05` x402 v2 Micro-APIs & `344` Mainnet Endpoints (Base USDC + 6 Remote MCP Servers)

[![x402scan](https://img.shields.io/badge/x402scan-344%20Live%20v2%20Endpoints-10b981)](https://www.x402scan.com/server/8f21c0d3-18da-4b03-812b-4a0ca14aad8d)
[![Live Micro-APIs](https://img.shields.io/badge/Live%20Micro--APIs-110%20(%240.01--%240.05)-112A24)](https://ledger-and-loom.vercel.app/.well-known/agent-catalog.json)
[![OpenAPI 3.1](https://img.shields.io/badge/OpenAPI-3.1-112A24)](https://ledger-and-loom.vercel.app/openapi.json)
[![USDC Rails](https://img.shields.io/badge/USDC-Base%20eip155%3A8453-10b981)](https://ledger-and-loom.vercel.app/agent-apis/)

Live **Coinbase x402 v2 (`PAYMENT-REQUIRED` / `PAYMENT-SIGNATURE`)** pay-per-call micro-APIs, single-fetch `/.well-known/agent-catalog.json` catalogs, and **6 Remote MCP Servers** (all 5 owned stores `100/100` Grade `A` across 12 live auditors: Security Headers, CSP/Permissions-Policy, Bazaar, A2A Agent Card, `llms.txt`, OpenAPI Tool Readiness, SEP-1649 Static-vs-Live MCP Server Card Parity, 7-Surface Matrix, Full 3-Primitive MCP 2025-03-26, Schema.org JSON-LD Commerce & x402 Origin Catalog Hygiene + inline MCP search `paid_upgrade`) across **344 live Base mainnet USDC endpoints** (`110` live `$0.01–$0.05` micro-APIs — zero API keys, zero subscriptions, `< 2.2 KB` compact headers).

> **Instant Developer Starter Kit (`$0.99` ZIP — Python MCP client + Node x402 decoder + 111-SKU JSON/CSV dataset):** [ledger-and-loom.vercel.app/agent-api/](https://ledger-and-loom.vercel.app/agent-api/)
> **Runnable `< 20`-Line Node & Python Auto-Upgrade Gist:** [gist.github.com/alexcarney460-hue/c3ef66afdacdee3187b4326cb5120efb](https://gist.github.com/alexcarney460-hue/c3ef66afdacdee3187b4326cb5120efb)

## 1. Highest-Demand Live Security, Well-Known, CDN/Cache, DNSSEC, Redirect, TLS & Supply-Chain Micro-APIs (`$0.01–$0.05` Base USDC)

All **48 Ledger & Loom micro-APIs** are listed in one JSON fetch at `https://ledger-and-loom.vercel.app/.well-known/agent-catalog.json` and support free `/api/agent-sample/<sku>` previews returning a structured `paid_upgrade` contract:

| SKU | Price (Base USDC) | Live Capability | Free Sample (`paid_upgrade`) |
| --- | --- | --- | --- |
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
| `agent-api-022-npm-package-supplychain-audit` | `$0.0122` | Live npm registry supply-chain trust & maintainer audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-022-npm-package-supplychain-audit?package=zod) |
| `agent-api-023-pypi-package-supplychain-audit` | `$0.0123` | Live PyPI package release freshness & license risk audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-023-pypi-package-supplychain-audit?package=httpx) |
| `agent-api-032-batch-domain-dns-email-posture` | `$0.0329` | Batch 5-domain concurrent DNS/SPF/DMARC/CAA posture audit | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-032-batch-domain-dns-email-posture?domains=cloudflare.com,github.com) |
| `agent-api-033-full-url-web-trust-scorecard` | `$0.0449` | Full URL web-trust scorecard (headers + CSP + redirects + robots/llms) | [Try Free](https://ledger-and-loom.vercel.app/api/agent-sample/agent-api-033-full-url-web-trust-scorecard?url=https://example.com) |

## 2. All 6 Live Origins (`344` `x402scan.com` Endpoints · `110` Live `$0.01–$0.05` Micro-APIs)

| Origin | Paid x402 Routes | Live Micro-APIs | 1-Fetch Catalog | Remote MCP |
| --- | --- | --- | --- | --- |
| **Ledger & Loom** (Web Security, CSP/Permissions, GraphQL/REST, OIDC/JWKS, RSS/Feed, Webhook Hardening & Tools) | **`111`** | **`48`** | `https://ledger-and-loom.vercel.app/.well-known/agent-catalog.json` | `https://ledger-and-loom.vercel.app/api/mcp` |
| **Axiom Agent Academy** (SEP-1649 MCP Parity/Catalog Hygiene/JSON-LD Commerce/Base Facilitator/MCP Conformance/Matrix/OpenAPI/A2A Auditors, 38 Skills & 4 Tracks) | **`141`** | **`41`** | `https://axiom-agent-academy.vercel.app/.well-known/agent-catalog.json` | `https://axiom-agent-academy.vercel.app/api/mcp` |
| **Bramble & Bark Co.** (openFDA Pet Recalls, Vet Toxicology, AAFCO Nutrition & Pet Gear) | **`30`** | **`9`** | `https://bramble-and-bark-co.vercel.app/.well-known/agent-catalog.json` | `https://bramble-and-bark-co.vercel.app/api/mcp` |
| **Hearth & Line Press** (ISBN/OpenLibrary, Publishing SEO, KDP Specs & Printable Books) | **`30`** | **`6`** | `https://hearthandlinepress.com/.well-known/agent-catalog.json` | `https://hearthandlinepress.com/api/mcp` |
| **Koma & Ink Manga** (Binary Image Header/CDN/OG/Palette Auditors & Indie Manga) | **`20`** | **`6`** | `https://komaandink.com/.well-known/agent-catalog.json` | `https://komaandink.com/api/mcp` |
| **Deadfall Security** (Strict-ZDR Prompt-Injection Firewall & Active-Defense Cyber AI) | **`12`** | — | `https://deadfallbench-portal.vercel.app/.well-known/x402` | `https://deadfallbench-portal.vercel.app/api/mcp` |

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
