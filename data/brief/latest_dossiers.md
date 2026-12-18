# X3 signal dossiers — data to 2026-12-18 00:00 UTC

Information only — no call. The flags have NOT passed their test (Workstream B: primary p = 0.92); they must never block a trade. Live verdict after 60 live signals.

## ETH SHORT — PW ACC — entry 2026-12-15 02:00 UTC (closed 2026-12-17 10:45, -1.02R)

| Entry | Stop | Target (3R) | Stop % | G3 | 200-DMA |
|---|---|---|---|---|---|
| 1388.62 | 1426.03 | 1276.39 | 2.69% | TAKE (OI up 7d) | below |

| Feature (vs past shorts) | Value | Pct | Third | Past R in that third (n, 95% CI) |
|---|---|---|---|---|
| oi_chg_7d ★ | +3.03% | 0.61 | MID | +0.13R (n=168, -0.14..+0.39) |
| oi_chg_24h | +0.33% | 0.45 | MID | +0.04R (n=169, -0.21..+0.32) |
| retail_ls_pct90 | 0.248 | 0.05 | LOW | -0.02R (n=165, -0.28..+0.24) |
| taker_ls_24h | 0.891 | 0.07 | LOW | +0.08R (n=154, -0.18..+0.36) |
| premium_8h | -0.0512% | 0.29 | LOW | +0.09R (n=198, -0.14..+0.34) |
| dvol_pct365 | 0.872 | 0.88 | HIGH | -0.13R (n=83, -0.48..+0.25) |
| perp_cvd_4h | -0.091 | 0.25 | LOW | +0.35R (n=199, +0.10..+0.61) |
| perp_cvd_24h | -0.040 | 0.57 | MID | +0.07R (n=199, -0.17..+0.32) |
| dist_wlevel_R | 3.90R | 0.72 | HIGH | +0.25R (n=199, +0.01..+0.50) |

- Book reference: 597 past shorts, +0.15R.
- Case against: dvol_pct365 in HIGH third (pct 0.88): past same-side trades there averaged -0.13R (n=83, 95% CI -0.48..+0.25) vs book +0.15R
- Case against that: that CI includes the book mean -> not distinguishable from normal; best third: perp_cvd_4h LOW +0.35R (n=199)
- Flags: F5 (short, DVOL high in its year)
- Data gaps: funding after 2026-08-31 not settled (counted 0); no Hyperliquid snapshot history

## XRP SHORT — PW ACC — entry 2026-12-15 02:00 UTC (closed 2026-12-15 12:45, -1.04R)

| Entry | Stop | Target (3R) | Stop % | G3 | 200-DMA |
|---|---|---|---|---|---|
| 0.7484 | 0.7603 | 0.7127 | 1.59% | SKIP (OI down/unknown) | below |

| Feature (vs past shorts) | Value | Pct | Third | Past R in that third (n, 95% CI) |
|---|---|---|---|---|
| oi_chg_7d ★ | -0.68% | 0.36 | MID | +0.13R (n=168, -0.14..+0.39) |
| oi_chg_24h | +0.32% | 0.44 | MID | +0.04R (n=169, -0.21..+0.30) |
| retail_ls_pct90 | 0.047 | 0.01 | LOW | -0.02R (n=165, -0.28..+0.23) |
| taker_ls_24h | 0.779 | 0.01 | LOW | +0.08R (n=154, -0.19..+0.38) |
| premium_8h | -0.0683% | 0.08 | LOW | +0.09R (n=198, -0.14..+0.34) |
| dvol_pct365 | n/a | — | — | n/a |
| perp_cvd_4h | -0.086 | 0.29 | LOW | +0.35R (n=199, +0.09..+0.60) |
| perp_cvd_24h | -0.023 | 0.82 | HIGH | +0.16R (n=199, -0.09..+0.40) |
| dist_wlevel_R | 8.85R | 0.80 | HIGH | +0.25R (n=199, +0.00..+0.52) |

- Book reference: 597 past shorts, +0.15R.
- Case against: retail_ls_pct90 in LOW third (pct 0.01): past same-side trades there averaged -0.02R (n=165, 95% CI -0.28..+0.23) vs book +0.15R
- Case against that: that CI includes the book mean -> not distinguishable from normal; best third: perp_cvd_4h LOW +0.35R (n=199)
- Flags: F4 (short, OI falling 7d (G3 skip))
- Data gaps: funding after 2026-08-31 not settled (counted 0); no DVOL for this coin; no Hyperliquid snapshot history
