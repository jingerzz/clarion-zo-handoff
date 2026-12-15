# Aschenbrenner / Situational Awareness LP — Forced-Liquidation Research (2026-07-30)

Event-driven research project on the unwind of Leo Aschenbrenner's Situational Awareness LP, whose public book was sold in bulk to Citadel on 7/30/26 (WSJ). Both sides of the fund's book, researched the day of the event. Sourced from the operator's Dropbox research drops (two zips, 7/30); restructured here into one project.

## Layout

- `longbook/` — the fund's six core longs (13F Q1-26), ranked as forced-selling dislocation buys: **CORZ #1, BE #2, IREN #3, CRWV #4, APLD #5, SNDK #6**, plus the **SKHY #7 addendum (added 7/31)** — SK hynix, the fund's named memory long, never in the 13F (Korean listing isn't a 13(f) security), tradeable since the 7/10/26 Nasdaq ADS listing. SKHY levels are manual/provisional on 16 sessions (`SKHY_brief.md`; raw files use `_sincelisting` naming, 25-bin profile). Tiered entries / stops / targets per name. Also contains `WARSH_scenario_20260730.md` (macro tightening scenario note, referenced by both books).
- `shortbook/` — the fund's short side: five largest 13F put lines (SMH, NVDA, ORCL, AVGO, AMD) + ADBE (confirmed true short, not in 13F). Verdicts: **ORCL thesis short (wait for bounce), ADBE tactical short (active), SMH hedge only, AVGO/NVDA avoid, AMD do not short.**

Each book: `README.md` (verdict table + quick-reference levels), `briefs/` (one .md per name), `raw/` (1-yr OHLCV CSVs, 50-bin volume profiles, trade-levels JSON, 13F CSVs, 7/30 intraday snapshots, `sources_manifest.md`).

## Key asymmetry

Citadel bought the whole book: the longs face measured **distribution into strength**; the shorts are being **covered — mechanical buying pressure** in the semis. Squeeze premium is being added to the semi shorts and drained from ADBE. ORCL is where both books meet (the Warsh scenario expressed as a short).

## Clarion overlaps

- **IREN** — active Clarion position (`~/clarion/theses/IREN.md`); longbook brief ranks it #3.
- **ADBE** — existing Clarion thesis page; shortbook has it as the one active short.
- Levels in these briefs are the fund-event research's own (single-stock-strat-v2), not Clarion thesis add zones. Any actual trade still goes through `clarion/DEPLOYMENT-CHECKLIST.md`.

## Public site (added 2026-07-30)

- `site/content.json` — hand-authored humanized copy per ticker (edit this, then rebuild)
- `site/build_site_data.py` — merges content + trade levels + volume profiles → `site/site-data.json`
- `site/site-data.json` — served live by the `/api/sa/data` Zo Space route (mtime-cached; edits appear on rebuild, no redeploy)
- `site/leads.jsonl` — contact-form submissions (append-only; each also triggers an email notification via /zo/ask + Haiku)
- Routes: `https://cis.zo.space/situational-awareness` (hub), `/sa/:ticker` (13 briefs incl. SKHY), `/situational-awareness/methodology`, APIs `/api/sa/{data,prices,contact}`. Homepage carries a featured banner.
- Per-ticker overrides: tickers can carry `profileMeta` (chart header/window text) and `levels.asof`/`levels.asofNote` (kicker date + trade-plan intro) in `build_site_data.py` — added for SKHY's since-listing profile and Jul-31 provisional levels.

## Substack (added 2026-07-30)

- `substack/` — blog-post version of the event + site story: `SA-unwind-substack-post.docx` (visuals embedded), `post.md`, `assets/` (hero + 4 data charts + site screenshot, full quality)

## Freshness

All prices/levels as of 7/30/26 intraday (~12:41 ET longbook, ~15:30 ET shortbook). SKHY addendum: 7/31/26, hand-computed on 16 sessions since listing (its 7/31 bar is provisional, from the intraday feed). OHLCV through 7/29 close (SKHY through 7/31). 13F data is 3/31/26-stale. AMD Q2 (early Aug), SNDK FQ4 (early Aug), and NVDA FQ2-27 (late Aug) earnings postdate this snapshot.
