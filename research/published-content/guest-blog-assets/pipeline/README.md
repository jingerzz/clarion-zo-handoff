# Guest-blog PDF pipeline (preserved from 2026-07-28 session)

Produces the branded Elendil/Clarion essay PDF from a markdown source. Used for
`guest-blog-aspiring-investors-ai-v3.pdf`.

## Files
- `fetch_data.py` — pulls live data: Shiller CAPE (Yale xls) spliced with multpl.com current months, S&P 500 daily history + META/MSFT daily closes via yfinance. Writes CSVs.
- `build_charts.py` — renders the 4 article PNGs (CAPE history, ≥20% drawdown timeline, META/MSFT limit-order fills, AI assist-vs-own diagram) in the Elendil palette (Paper `#FAF7F2`, Ink `#1A1A1A`, Gold `#C9A227`).
- `build_pdf.py` — markdown → HTML (python-markdown, extra+smarty) → WeasyPrint Letter PDF. Injects figures after exact anchor sentences (asserts if anchor text drifts), masthead with `Elendil Wash/brand-assets/official/elendil-horizontal-ink.svg`, byline band, 7.8pt disclaimer block, page footers.
- `fonts/` — Cormorant (display) + Source Serif 4 (body), registered via `@font-face` in the build script.

## To reuse for a new post
1. Edit the `W` working-dir constant, `SRC`/`OUT` paths, and the `figures` anchor dict in `build_pdf.py`.
2. `pip install weasyprint markdown matplotlib yfinance pandas openpyxl` (original venv was conversation-scratch `chartenv/`, not preserved — 310MB).
3. Run fetch → charts → pdf; then render pages (`pdftoppm -png -r 80`) and visually inspect every page for orphaned headings, mid-phrase byline wraps, label collisions.

## Style invariants (house rules)
- Byline: **the Principal · Co-Founder and Managing Director, Elendil Labs · Founder and President, Clarion Intelligence Systems** — wrap only at the `·` separator between titles, never mid-phrase.
- Chart source lines printed on every image (Shiller/multpl, yfinance, TastyTrade ledger).
- Verify every yield/valuation number live before publishing (yfinance ^IRX for T-bills).
- Non-advice disclaimer as final small-print block.
- Substack CTA: https://elendillabs.substack.com
