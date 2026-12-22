# X3 signal dossiers — data to 2026-12-22 00:00 UTC

Information only — no call. The flags have NOT passed their test (Workstream B: primary p = 0.92); they must never block a trade. Live verdict after 60 live signals.

## ETH LONG — PW ACC — entry 2026-12-19 04:00 UTC (closed 2026-12-20 14:15, -1.02R)

| Entry | Stop | Target (3R) | Stop % | G3 | 200-DMA |
|---|---|---|---|---|---|
| 1557.65 | 1513.71 | 1689.47 | 2.82% | n/a (long) | below |

| Feature (vs past longs) | Value | Pct | Third | Past R in that third (n, 95% CI) |
|---|---|---|---|---|
| oi_chg_7d | +8.71% | 0.63 | MID | +0.10R (n=174, -0.16..+0.36) |
| oi_chg_24h ★ | +2.26% | 0.34 | MID | +0.24R (n=173, -0.04..+0.53) |
| retail_ls_pct90 ★ | 0.003 | 0.09 | LOW | +0.15R (n=172, -0.11..+0.42) |
| taker_ls_24h | 0.971 | 0.10 | LOW | -0.07R (n=166, -0.33..+0.18) |
| premium_8h ★ | -0.0430% | 0.20 | LOW | +0.35R (n=245, +0.13..+0.58) |
| dvol_pct365 | 0.853 | 0.90 | HIGH | -0.06R (n=92, -0.39..+0.28) |
| perp_cvd_4h | 0.046 | 0.64 | MID | +0.04R (n=247, -0.17..+0.26) |
| perp_cvd_24h | 0.025 | 0.67 | HIGH | +0.36R (n=247, +0.15..+0.59) |
| dist_wlevel_R | 1.00R | 0.34 | MID | +0.14R (n=494, -0.01..+0.31) |

- Book reference: 741 past longs, +0.20R.
- Case against: taker_ls_24h in LOW third (pct 0.10): past same-side trades there averaged -0.07R (n=166, 95% CI -0.33..+0.18) vs book +0.20R
- Case against that: that CI excludes the book mean; best third: perp_cvd_24h HIGH +0.36R (n=247)
- Flags: F6 (long below 200-DMA)
- Data gaps: funding after 2026-08-31 not settled (counted 0); no Hyperliquid snapshot history
