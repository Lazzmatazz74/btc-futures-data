# X3 signal dossiers — data to 2026-12-25 00:00 UTC

Information only — no call. The flags have NOT passed their test (Workstream B: primary p = 0.92); they must never block a trade. Live verdict after 60 live signals.

## XRP LONG — PW ACC — entry 2026-12-24 18:00 UTC (OPEN)

| Entry | Stop | Target (3R) | Stop % | G3 | 200-DMA |
|---|---|---|---|---|---|
| 0.8166 | 0.7907 | 0.8943 | 3.17% | n/a (long) | below |

| Feature (vs past longs) | Value | Pct | Third | Past R in that third (n, 95% CI) |
|---|---|---|---|---|
| oi_chg_7d | +9.17% | 0.65 | MID | +0.10R (n=174, -0.15..+0.36) |
| oi_chg_24h ★ | +13.75% | 0.90 | HIGH | -0.13R (n=174, -0.36..+0.12) |
| retail_ls_pct90 ★ | 0.078 | 0.40 | MID | +0.23R (n=172, -0.03..+0.50) |
| taker_ls_24h | 0.837 | 0.01 | LOW | -0.07R (n=166, -0.32..+0.19) |
| premium_8h ★ | -0.0175% | 0.47 | MID | +0.26R (n=245, +0.03..+0.48) |
| dvol_pct365 | n/a | — | — | n/a |
| perp_cvd_4h | 0.025 | 0.45 | MID | +0.02R (n=247, -0.19..+0.24) |
| perp_cvd_24h | 0.033 | 0.77 | HIGH | +0.36R (n=247, +0.15..+0.58) |
| dist_wlevel_R | 0.68R | 0.25 | LOW | +0.31R (n=248, +0.09..+0.55) |

- Book reference: 742 past longs, +0.19R.
- Case against: oi_chg_24h in HIGH third (pct 0.90): past same-side trades there averaged -0.13R (n=174, 95% CI -0.36..+0.12) vs book +0.19R
- Case against that: that CI excludes the book mean; best third: perp_cvd_24h HIGH +0.36R (n=247)
- Flags: F6 (long below 200-DMA), F1 (long, 24h OI jump (top third))
- Data gaps: funding after 2026-08-31 not settled (counted 0); no DVOL for this coin; no Hyperliquid snapshot history
