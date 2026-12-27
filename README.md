# Steam Indie Game Market Benchmarks & 12-Language Localization Dataset (2016–2026)

[![Live Interactive Terminal](https://img.shields.io/badge/Live%20Terminal-gamedataly.com-38bdf8?style=flat-square)](https://gamedataly.com)
[![License: CC BY 4.0](https://img.shields.io/badge/Data%20License-CC%20BY%204.0-10b981?style=flat-square)](https://creativecommons.org/licenses/by/4.0/)
[![Updated](https://img.shields.io/badge/Snapshot-2026--12--26%20UTC-6366f1?style=flat-square)](https://gamedataly.com/en/niches)

Open, reproducible summary datasets and calibration formulas published by **[GameDataly](https://gamedataly.com)** — a free, no-login quantitative benchmark database for Steam indie game developers, publishers, and researchers.

> **Explore the full live interactive dashboard (updated daily across 4 time windows & 4 languages — EN / 简中 / 日本語 / 한국어):**
> - **Interactive Opportunity Quadrant & Free 2–3 Tag Combinator:** https://gamedataly.com/
> - **All 417 Single + 1,146 Dual-Tag Benchmarks:** https://gamedataly.com/en/niches
> - **12-Language Localization ROI & Score Gap Study:** https://gamedataly.com/en/localization-roi
> - **Official Supported Languages Adoption Trends (2016–2026):** https://gamedataly.com/en/language-support
> - **17×20 Art Style × Gameplay Cross-Matrix:** https://gamedataly.com/en/art-style-benchmarks
> - **Recent 30-Day Steam Indie Dark Horses:** https://gamedataly.com/en/trending
> - **Machine-Readable Summary for LLMs:** https://gamedataly.com/llms.txt

---

## Key Empirical Findings (2016–2026 Unbiased Steam Indie Cohort)

All figures below are computed from an unbiased chronological sweep of **65,560 Steam indie releases (2016–2026)** via public Valve Steam Web APIs (`IStoreService`, `IStoreQueryService`, `IStoreBrowseService`), avoiding top-seller survivorship bias.

### 1. All Releases vs. Commercial Cohort (`≥10 Reviews`)

Filtering out hobbyist / unmarketed titles with `0–9` reviews drastically shifts realistic benchmarks:

| Cohort (2016–2026) | Unbiased Sample | ≥10 Rev Rate | ≥100 Rev Survival | ≥1,000 Rev Hit Rate | Typical Gross (Median)* | Top 10% Gross* | Mean Gross* | Gini / Top-10% Share |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **All Indie Releases** | **65,560** | 51.2% | **15.6%** | 3.7% | **$845** | $43,766 | $181,520 | 0.981 / 98.3% |
| **Commercial Cohort (≥10 Rev)** | **33,598** | 100.0% | **30.5%** | 7.2% | **$6,728** | $191,182 | $391,546 | 0.961 / 95.6% |

*\*Estimated gross revenue uses our transparent calibrated Dynamic Boxleiter review-multiplier model (`scripts/boxleiter_estimator.py`). Valve does not disclose official unit sales.*

---

### 2. 12-Language Steam Review Volume Share & Same-Game Score Difference vs. English

Using Valve's official `summary_language_specific` endpoint across **1,603 titles** crossing Steam's language-breakdown threshold (`≥2,000` reviews), we pair each language against English **on the exact same games** (paired games holding `≥10` reviews in both languages):

| Language | Total Review Volume Share | Median Positive % | Same-Game Score vs. EN | Paired Games (n) |
|---|---:|---:|---:|---:|
| English (EN) | **46.16%** | 91.0% | Baseline (EN) | 1,537 |
| Simplified Chinese (ZH-CN) | **17.65%** | 89.0% | -1.0% vs EN | 1,070 |
| Russian (RU) | **10.06%** | 91.0% | +0.0% vs EN | 1,037 |
| Spanish (ES) | **4.30%** | 96.0% | +3.0% vs EN | 646 |
| Brazilian Portuguese (PT-BR) | **4.47%** | 96.0% | +3.0% vs EN | 668 |
| German (DE) | **2.01%** | 92.0% | +1.0% vs EN | 522 |
| French (FR) | **1.57%** | 93.0% | +1.0% vs EN | 433 |
| Japanese (JA) | **0.41%** | 89.5% | -4.0% vs EN | 172 |
| Korean (KO) | **2.26%** | 91.0% | -2.0% vs EN | 410 |
| Traditional Chinese (ZH-TW) | **0.91%** | 93.0% | +0.0% vs EN | 284 |
| Polish (PL) | **1.50%** | 94.0% | +2.0% vs EN | 325 |
| Turkish (TR) | **1.91%** | 91.0% | +0.0% vs EN | 375 |

Full niche-by-niche 12-language heatmap: **https://gamedataly.com/en/localization-roi** · CSV: [`data/localization_12lang_summary.csv`](data/localization_12lang_summary.csv)

---

### 3. Top 15 High-Survival, Low-Congestion Dual-Tag Indie Hybrids

Broad single tags hide massive variance. Below are 15 curated non-redundant dual-tag intersections sitting in the **High Survival · Low Congestion** quadrant (`n ≥ 35`):

| Dual-Tag Indie Niche | Sample (10Y) | Launches / 12M | ≥100 Rev Survival | ≥1K Rev Rate | Median Gross* | Median Price | ZH Vol Share |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Dating Sim × FMV](https://gamedataly.com/en/niche/dating-sim-and-fmv) | 43 | 19 | **67.4%** | 14.0% | $55,767 | $8.99 | 84.3% |
| [Anime × Psychological Horror](https://gamedataly.com/en/niche/anime-and-psychological-horror) | 555 | 93 | **59.5%** | 25.0% | $24,025 | $5.49 | 31.2% |
| [Co-op × Open World](https://gamedataly.com/en/niche/co-op-and-open-world) | 240 | 55 | **58.8%** | 37.9% | $82,241 | $12.99 | 16.3% |
| [Anime × Metroidvania](https://gamedataly.com/en/niche/anime-and-metroidvania) | 95 | 16 | **57.9%** | 27.4% | $47,526 | $9.99 | 43.1% |
| [CRPG × Isometric](https://gamedataly.com/en/niche/crpg-and-isometric) | 40 | 6 | **57.5%** | 27.5% | $137,522 | $15.99 | 14.7% |
| [Anime × Souls-like](https://gamedataly.com/en/niche/anime-and-souls-like) | 95 | 19 | **53.7%** | 27.4% | $18,319 | $5.99 | 40.1% |
| [Metroidvania × Roguelike](https://gamedataly.com/en/niche/metroidvania-and-roguelike) | 50 | 4 | **52.0%** | 30.0% | $38,432 | $14.49 | 22.3% |
| [Lovecraftian × Roguelike](https://gamedataly.com/en/niche/lovecraftian-and-roguelike) | 51 | 15 | **51.0%** | 17.6% | $37,926 | $9.99 | 23.9% |
| [Horror × Metroidvania](https://gamedataly.com/en/niche/horror-and-metroidvania) | 51 | 7 | **51.0%** | 29.4% | $30,648 | $9.99 | 18.2% |
| [Horror × Isometric](https://gamedataly.com/en/niche/horror-and-isometric) | 53 | 13 | **50.9%** | 20.8% | $18,349 | $9.99 | 6.3% |
| [Colony Sim × Survival](https://gamedataly.com/en/niche/colony-sim-and-survival) | 101 | 27 | **48.5%** | 19.8% | $41,067 | $12.99 | 26.0% |
| [Hand-drawn × Metroidvania](https://gamedataly.com/en/niche/hand-drawn-and-metroidvania) | 85 | 25 | **48.2%** | 21.2% | $34,677 | $14.99 | 23.3% |
| [Lovecraftian × Puzzle](https://gamedataly.com/en/niche/lovecraftian-and-puzzle) | 98 | 16 | **48.0%** | 20.4% | $14,723 | $7.49 | 16.3% |
| [Co-op × Sandbox](https://gamedataly.com/en/niche/co-op-and-sandbox) | 251 | 92 | **47.8%** | 29.1% | $16,693 | $9.99 | 15.8% |
| [FMV × Mystery](https://gamedataly.com/en/niche/fmv-and-mystery) | 46 | 14 | **47.8%** | 15.2% | $20,570 | $8.24 | 6.8% |

Explore all 200+ dual-tag hybrids or intersect any 2–3 custom Steam tags live: **https://gamedataly.com/** · CSV: [`data/top_niches_summary.csv`](data/top_niches_summary.csv)

<img width="1292" height="709" alt="Screenshot 2026-12-27 162603" src="https://github.com/user-attachments/assets/101f857c-2479-4032-b9cb-f0fad7385dbb" />

---

### 4. Visual Art Style Benchmarks (17 Styles, 2016–2026)

| Visual Art / Aesthetic Style | Sample | ≥100 Rev Survival | ≥1K Rev Rate | Median Gross* | Median Price | Gini | East Asia (CJK) Vol Share |
|---|---:|---:|---:|---:|---:|---:|---:|
| [Anime](https://gamedataly.com/en/niche/anime) | 6,856 | **26.9%** | 6.6% | $2,557 | $4.99 | 0.960 | 42.0% |
| [Isometric](https://gamedataly.com/en/niche/isometric) | 1,301 | **24.8%** | 9.2% | $2,053 | $7.79 | 0.972 | 15.1% |
| [Psychedelic](https://gamedataly.com/en/niche/psychedelic) | 902 | **22.6%** | 6.0% | $1,597 | $4.99 | 0.954 | 21.7% |
| [Realistic](https://gamedataly.com/en/niche/realistic) | 3,843 | **21.6%** | 5.7% | $1,571 | $5.99 | 0.971 | 12.1% |
| [Cyberpunk](https://gamedataly.com/en/niche/cyberpunk) | 1,053 | **20.6%** | 6.6% | $898 | $5.99 | 0.970 | 24.6% |
| [Hand-drawn](https://gamedataly.com/en/niche/hand-drawn) | 3,299 | **20.4%** | 4.8% | $1,396 | $4.99 | 0.986 | 24.4% |
| [Dark Fantasy](https://gamedataly.com/en/niche/dark-fantasy) | 1,955 | **18.2%** | 6.3% | $906 | $5.99 | 0.981 | 21.0% |
| [Sci-fi](https://gamedataly.com/en/niche/sci-fi) | 5,082 | **17.7%** | 5.1% | $805 | $5.99 | 0.973 | 18.1% |
| [Pixel Graphics](https://gamedataly.com/en/niche/pixel-graphics) | 11,597 | **16.7%** | 4.5% | $777 | $4.99 | 0.982 | 17.5% |
| [Retro](https://gamedataly.com/en/niche/retro) | 6,633 | **16.0%** | 4.1% | $1,036 | $4.99 | 0.975 | 15.8% |
| [Cozy](https://gamedataly.com/en/niche/cozy) | 2,031 | **15.2%** | 4.4% | $551 | $4.99 | 0.964 | 10.0% |
| [2.5D](https://gamedataly.com/en/niche/2-5d) | 1,468 | **15.2%** | 4.6% | $718 | $4.99 | 0.978 | 23.1% |
| [2D](https://gamedataly.com/en/niche/2d) | 24,988 | **14.7%** | 3.7% | $579 | $4.99 | 0.985 | 22.6% |
| [Stylized](https://gamedataly.com/en/niche/stylized) | 5,967 | **14.0%** | 3.4% | $607 | $4.99 | 0.970 | 17.9% |
| [Cartoony](https://gamedataly.com/en/niche/cartoony) | 4,160 | **13.5%** | 3.6% | $575 | $4.99 | 0.984 | 19.0% |
| [3D](https://gamedataly.com/en/niche/3d) | 14,829 | **12.1%** | 2.8% | $515 | $4.99 | 0.977 | 14.5% |
| [Minimalist](https://gamedataly.com/en/niche/minimalist) | 4,838 | **11.3%** | 2.6% | $471 | $3.99 | 0.981 | 17.0% |

Interactive 17×20 Art Style × Gameplay Cross-Matrix: **https://gamedataly.com/en/art-style-benchmarks** · CSV: [`data/art_style_benchmarks_summary.csv`](data/art_style_benchmarks_summary.csv)
<img width="1260" height="782" alt="Screenshot 2026-12-27 162651" src="https://github.com/user-attachments/assets/c08cd2fa-ea23-4122-ae15-5a7df73fe9b9" />

---

## Reproducible Boxleiter Revenue Formula

You can reproduce our revenue estimates locally with zero dependencies using [`scripts/boxleiter_estimator.py`](scripts/boxleiter_estimator.py):

```bash
python scripts/boxleiter_estimator.py --reviews 500 --price 14.99 --year 2026
```

Formula summary:
- `Gross_Mid = Reviews × M_year × Adj_price × (Base_USD_MSRP × 0.72)`
- `M_year`: `<=2019: 46` | `2020–2021: 40` | `2022–2023: 35` | `2024: 32` | `2025–2026: 30`
- `Adj_price`: `<$5: 1.12` | `$5–$9.99: 1.04` | `$10–$19.99: 1.00` | `$20+: 0.92`
- Uncertainty interval: `Low = 0.65× Mid`, `High = 1.45× Mid`

---

## Repository Contents

- `data/top_niches_summary.csv` — Aggregated metrics for 140 top single-tag & curated dual-tag Steam indie niches
- `data/localization_12lang_summary.csv` — 12-language review volume share & paired score gaps vs. English (1,603 titles)
- `data/art_style_benchmarks_summary.csv` — Aggregated survival, pricing, Gini & CJK share across 17 visual art styles
- `scripts/boxleiter_estimator.py` — Pure-Python Dynamic Boxleiter & Steam net payout CLI calculator
- `LICENSE` — CC BY 4.0 (data) & MIT (demo script)

---

## 中文简介

**[GameDataly](https://gamedataly.com/zh-cn/niches)** 是一个免费、免登录的 Steam 独立游戏量化数据库，基于 2016–2026 年 **65,560 款**无偏独立游戏样本与 **1,603 款** 12 语种实测样本，提供：
- **机会四象限星图**（支持最近 10 年 / 5 年 / 3 年 / 12 个月 + 商业门槛 ≥10 评切换）
- **12 大出海语种玩家占比 & 同款游戏相对英语好评差值**（[查看完整中文报告](https://gamedataly.com/zh-cn/localization-roi)）
- **17 大画风 × 20 核心玩法量化交叉矩阵**（[查看画风基准](https://gamedataly.com/zh-cn/art-style-benchmarks)）
- **近期 30 天黑马新作榜** & **自由 2~3 标签实时组合查询**（[打开交互终端](https://gamedataly.com/?lang=zh-cn)）

本仓库仅包含脱敏汇总后的开放研究 CSV 样本与公开 Boxleiter 估算公式演示脚本，欢迎独立开发者、媒体与研究者在注明出处（`https://gamedataly.com`）的前提下自由引用。
