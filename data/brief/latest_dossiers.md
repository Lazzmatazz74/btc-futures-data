# X3 signal dossiers — data to 2026-12-28 00:00 UTC

Information only — no call. The flags have NOT passed their test (Workstream B: primary p = 0.92); they must never block a trade. Live verdict after 60 live signals.

## ETH LONG — PW FSB — entry 2026-12-25 10:30 UTC (closed 2026-12-28 07:45, -1.01R)

| Entry | Stop | Target (3R) | Stop % | G3 | 200-DMA |
|---|---|---|---|---|---|
| 1604.21 | 1524.42 | 1843.58 | 4.97% | n/a (long) | below |

| Feature (vs past longs) | Value | Pct | Third | Past R in that third (n, 95% CI) |
|---|---|---|---|---|
| oi_chg_7d | -0.15% | 0.20 | LOW | +0.30R (n=175, +0.02..+0.57) |
| oi_chg_24h ★ | -0.24% | 0.15 | LOW | +0.32R (n=174, +0.05..+0.59) |
| retail_ls_pct90 ★ | 0.026 | 0.24 | LOW | +0.14R (n=173, -0.13..+0.42) |
| taker_ls_24h | 1.041 | 0.29 | LOW | -0.07R (n=166, -0.32..+0.20) |
| premium_8h ★ | -0.0553% | 0.07 | LOW | +0.35R (n=245, +0.12..+0.59) |
| dvol_pct365 | 0.772 | 0.85 | HIGH | -0.10R (n=92, -0.42..+0.24) |
| perp_cvd_4h | -0.025 | 0.10 | LOW | +0.11R (n=248, -0.12..+0.35) |
| perp_cvd_24h | -0.007 | 0.28 | LOW | +0.10R (n=248, -0.11..+0.34) |
| dist_wlevel_R | 1.33R | 0.39 | MID | +0.14R (n=494, -0.01..+0.29) |

- Book reference: 742 past longs, +0.19R.
- Case against: dvol_pct365 in HIGH third (pct 0.85): past same-side trades there averaged -0.10R (n=92, 95% CI -0.42..+0.24) vs book +0.19R
- Case against that: that CI includes the book mean -> not distinguishable from normal; best third: premium_8h LOW +0.35R (n=245)
- Flags: F6 (long below 200-DMA)
- Data gaps: funding after 2026-08-31 not settled (counted 0); no Hyperliquid snapshot history
