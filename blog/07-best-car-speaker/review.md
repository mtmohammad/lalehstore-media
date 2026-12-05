# Review: 07 بهترین باند ماشین در سال ۱۴۰۵؛ گرد و بیضی، با آمپلی و بدون آمپلی
Date: 2026-12-05 (1405-09-14) · Type: pillar (باند) · Focus keyword: بهترین باند ماشین · Slug: best-car-speaker · Words: ~2,560

## Pre-writing
- Cannibalization: no post on speakers (only old «باند پایونیر 6975» story post 12597, different intent). Component pillar 57368 covers component vs coax briefly → linked both ways.
- Intent: buying-guide
- Stock: all 34 in-stock car speakers listed via Store API; every linked product re-checked in stock (wc/v3 stock_status) before publishing.
- Information gain: 1) sensitivity @2.83 V vs @1 W/1 m explained with derived watts (2.83²/4 ≈ 2 W, /3 ≈ 2.67 W) — shop pages compare these raw; 2) official-spec table of 10 in-stock coax/6x9 models; 3) no-amp rule (3 Ω + ≥ 91 dB @2.83 V) with the qualifying models; 4) three compatible setups from in-stock parts; 5) exact warranty wording per brand.
- Search Console: not pulled this run (device browser/GSC session unstable at research time).

## Fact-check
| # | Claim | Source | Evidence | Status |
|---|---|---|---|---|
| 1 | Stadium 62F 85 W RMS, 3 Ω, 93 dB @2.83 V, 45 Hz–40 kHz | global.jbl.com STADIUM62F | "85Wrms, 255W peak"; "3.0ohms"; "93dB"; "45Hz – 40kHz" | VERIFIED |
| 2 | REF 9633ix 100 W RMS, 3 Ω, 94 dB, 46 Hz–30 kHz, 3-way | harmanaudio REFERENCE 9633IX | "100W RMS, 300W peak"; "94dB" | VERIFIED |
| 3 | KFC-PS1797 17 cm 2-way, 100 W RMS, 4 Ω, 88 dB/W/m, 73–18k, depth 48 mm | jvckenwood sg pm_ps | "88 dB/ W / m"; "48mm" | VERIFIED |
| 4 | Stage3 9637 75 W RMS, 3 Ω, 93 dB | JBL Stage3 spec sheet | "75Wrms, 375W peak" | VERIFIED |
| 5 | Club 6520 50 W RMS, 3 Ω, 92 dB | JBL Club spec sheet | "50W RMS, 150W peak" | VERIFIED |
| 6 | GX9638 100 W RMS, 2.3 Ω, 94 dB; peak differs (JBL 210 W vs store 300 W) → peak omitted | JBL GX spec sheet + store | "100Wrms"; "2.3 ohms" | VERIFIED / peak REMOVED |
| 7 | Alpha 6530 40 W RMS, 4 Ω, 91 dB, 3-way | harmanaudio ALPHA 6530 | "40Wrms"; "91dB" | VERIFIED |
| 8 | Stage1 9631 60 W RMS, 4 Ω, 89 dB | JBL Stage1 spec sheet | "60Wrms, 300W peak" | VERIFIED |
| 9 | Stage2 634 40 W RMS, 4 Ω, 91 dB | JBL Stage2 OM | "40Wrms, 250W peak" | VERIFIED |
| 10 | Club 64SQ 75 W, 3 Ω, 93 dB, carbon/silk, 0/+3 | Store API 57452 | attributes | VERIFIED |
| 11 | Depth 9633ix 77.8 mm, 9631 76 mm | Store API attributes | | VERIFIED |
| 12 | Carozeria CRX-6986 / Zenon ZN-967 4 Ω, 90 dB, «12 ماه گارانتی» | Store API | power figures inconsistent (e.g. CRX-6926 300 W RMS) → no power quoted | VERIFIED (ohm/sens only) |
| 13 | Warranty wording per brand | Store API attributes | copied | VERIFIED |
| 14 | A704 4×70/4×90; PS804EX 4×80/4×110 | Store API | | VERIFIED |
| 15 | 2.83 V → 2 W @4 Ω, 2.67 W @3 Ω; ×2 power ≈ +3 dB; 88 dB/W ≈ 91 dB @2.83 V for 4 Ω | P = V²/R; 10·log10(2) = 3.01 | DERIVED |
| 16 | Stadium 62F 2-way, Club 6520 2-way coax | JBL model pages (F / coaxial) | | VERIFIED |

Kappa 693M (in stock) not used: no official page for the «693M» variant found (only K693.9i / Kappa 693 legacy).

Banned-content scan: 0 hits (no price, no ۱۴۰۵ outside title, no em dash).
Slop check: none.

## On-page
Rank Math title 53 chars · meta 137 chars · Internal links: 21 (4 posts, 2 categories, 15 products) · External: 0 (official sources named in text) · Images 3 + featured

## Score
| Category | Score | Max | Notes |
|---|---|---|---|
| A Accuracy & evidence | 28 | 30 | |
| B Reader value | 23 | 25 | |
| C On-page SEO & links | 16 | 20 | no external link, GSC not pulled, links above 14 |
| D AI-citation readiness | 14 | 15 | |
| E Technical & publishing | 8 | 10 | |
| **Total** | **89** | **100** | |

P0 issues: none
Live checks: images 200 ✓ · Rank Math title/desc live ✓ · schema Article ✓ · robots index ✓ · 390px page no overflow (375), table scrolls in wrapper ✓
DECISION: PUBLISHED post 58360
