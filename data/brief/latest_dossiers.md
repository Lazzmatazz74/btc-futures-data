# X3 signal dossiers — data to 2026-12-09 00:00 UTC

Information only — no call. The flags have NOT passed their test (Workstream B: primary p = 0.92); they must never block a trade. Live verdict after 60 live signals.

## BTC SHORT — SW ACC — entry 2026-12-03 13:00 UTC (OPEN)

| Entry | Stop | Target (3R) | Stop % | G3 | 200-DMA |
|---|---|---|---|---|---|
| 51413.1 | 55992.1 | 37676.1 | 8.91% | TAKE (OI up 7d) | below |

| Feature (vs past shorts) | Value | Pct | Third | Past R in that third (n, 95% CI) |
|---|---|---|---|---|
| oi_chg_7d ★ | +21.53% | 0.97 | HIGH | +0.48R (n=166, +0.19..+0.76) |
| oi_chg_24h | +13.89% | 0.99 | HIGH | +0.34R (n=168, +0.07..+0.62) |
| retail_ls_pct90 | 0.998 | 0.94 | HIGH | +0.36R (n=162, +0.08..+0.66) |
| taker_ls_24h | 1.090 | 0.65 | MID | -0.01R (n=152, -0.28..+0.27) |
| premium_8h | -0.0474% | 0.36 | MID | +0.21R (n=195, -0.04..+0.45) |
| dvol_pct365 | 0.999 | 1.00 | HIGH | -0.14R (n=82, -0.49..+0.20) |
| perp_cvd_4h | -0.064 | 0.50 | MID | +0.00R (n=197, -0.22..+0.25) |
| perp_cvd_24h | -0.054 | 0.37 | MID | +0.06R (n=197, -0.19..+0.31) |
| dist_wlevel_R | open air | 0.91 | HIGH | +0.22R (n=197, -0.03..+0.48) |

- Book reference: 591 past shorts, +0.14R.
- Case against: dvol_pct365 in HIGH third (pct 1.00): past same-side trades there averaged -0.14R (n=82, 95% CI -0.49..+0.20) vs book +0.14R
- Case against that: that CI includes the book mean -> not distinguishable from normal; best third: oi_chg_7d HIGH +0.48R (n=166)
- Flags: F5 (short, DVOL high in its year)
- Data gaps: funding after 2026-08-31 not settled (counted 0); no Hyperliquid snapshot history
