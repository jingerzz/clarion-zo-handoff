# Clarion Intelligence Systems — House Style

**Reference sites:** https://www.clarionintelligencesystems.com/ and https://clarion-theses-operator.zocomputer.io/

Apply this style to every JSX file, React component, HTML page, report, blog post, zo.space route, or other publishable visual deliverable.

The aesthetic is a **light editorial financial-research note** — think the WSJ markets section or a Bridgewater research note. **Not** a dark Bloomberg terminal. No glassmorphism, no gradients, no neon. Restrained, quantitative, paper-feeling.

---

## 0. Elendil Labs — public house-style (SUPERSEDES §1–§3, §11 for PUBLIC deliverables)

> Added 2026-07-02. The public-facing surfaces of cis.zo.space were rebranded from
> Clarion Intelligence Systems to **Elendil Labs** (firm co-founded by the Principal &
> Co-Managing Director, https://elendillabs.com). This block governs **public** deliverables
> (cis.zo.space pages, public reports, shareable artifacts). **Internal / system**
> deliverables (repo, skills, `clarion/` data, automations, internal personas) keep
> the Clarion identity per the rebrand scope lock — see §1–§11 below for those.
> Source of truth for visuals: `Elendil Wash/design-system/DESIGN-TOKENS.md` +
> `brand-assets/official/brand-README.md`.

**DEFAULT BRAND = ELENDIL (2026-08-05, from the operator directly):** Most research and
content the operator produces is **Elendil-branded**, and most future work will be an
Elendil initiative. Assume Elendil unless the operator explicitly says a piece is
Clarion-branded — he will make a point of telling you when it is. Do not add
Clarion mentions (stack credits, dual bylines, footers) to Elendil pieces unless
asked; e.g. the July 2026 performance post carries zero Clarion mentions.
Publishing destination for Elendil content: the **Elendil Labs Substack**
(https://open.substack.com/pub/elendillabs).Monthly performance posts follow the series title pattern **"The Elendil
Portfolio: {Month}, {Year}"** with a thematic subtitle (first: "The Hedges paid
the rent in July", published 2026-08-05). Reusable intro boilerplate and the
published-vs-draft delta live in
`clarion/projects/content/july-2026-post/july-2026-post-PUBLISHED.md`.

**Entity roles (2026-08-05):** the operator is associated with BOTH companies — Founder
and President of Clarion Intelligence Systems, AND Co-Founder and Managing
Director of Elendil Labs. On Elendil pieces, attribute him via the Elendil
association only. **Research and portfolio management credits go to "Elendil
Research"** (the research arm) — credit line pattern:
`Research and portfolio management by Elendil Research. Not investment advice.`

**Attribution (public footer/byline):**
```
Managing Directors — Managing Directors, Elendil Labs
```
- Drop the Clarion "Founder and President" line on joint public surfaces.

**the operator's solo byline on Elendil-branded content (default since 2026-08-05):**
```
the Principal · Co-Founder and Managing Director, Elendil Labs
```

**Dual byline (only when the operator explicitly wants Clarion mentioned) — 2026-07-28 pattern:**
```
the Principal · Co-Founder and Managing Director, Elendil Labs · Founder and President, Clarion Intelligence Systems
```
- When both appear, lead with Elendil, then Clarion.
- Joint Elendil deliverables (with Co-Managing Director) keep the two-name Managing Directors line above.
- Footer pattern: 1px top hairline `rgba(84,81,75,0.45)`; flex layout, attribution left
  (weight 500, ink `#F7F7F4`), optional right-aligned metadata in graphite `#9A958C`
  small-caps. Include `cis.zo.space · elendillabs.com` link row.
- Nav brand: **"Elendil Labs"** as `<a href="https://elendillabs.com">`, uppercase,
  `letter-spacing: 0.42em`, weight 700, ~12px (the wordmark tracking).

**Color tokens — carbon dark (PUBLIC DEFAULT; light porcelain rejected as too low-contrast):**
```
bg           #1A1B1E        surface      #232427
ink (fg)     #F7F7F4        graphite     #9A958C      subtle #6C6A64
line         #54514B        lineFaint    rgba(84,81,75,0.25)   border rgba(84,81,75,0.45)
red (rare semantic negative)  #FF8A80     green (semantic up)  #42BE65
```
"Hierarchy without color": distinguish elements by ink weight / tone / hairline, not
hue. Color is the exception — reserve red for alerts/kill, green/red for price up/down.
No gold accent, no neon, no glow, no radial gradients.

**Typography:**
```
display (serif)  'Newsreader', 'Tiempos Headline', Georgia, serif   — headlines
ui / body (sans) 'Inter', 'Suisse Intl', -apple-system, sans-serif  — body, labels
figures (mono)   ui-monospace, 'SF Mono', Menlo, Consolas, monospace — numbers, tables (tabular-nums)
```
Load via `@import url('https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600;6..72,700&family=Inter:wght@400;500;600;700&display=swap')`.
**Square corners everywhere — `border-radius: 0`.** Hairline 1px borders do the
structural work. Generous whitespace. Serif Newsreader for display headlines; Inter
for body; mono tabular figures for all numerics.

**Public badge:** hide the "Built on Zo" badge via per-route
`<style>{`[data-zo-built-on-badge]{display:none!important}`}</style>`.

**Brand assets (PUBLIC — replace the Clarion assets in §11):**
| Asset | Space path | Notes |
|---|---|---|
| Favicon | `/assets/elendil-favicon.png` | Orbital ring mark (ink, transparent) — set in space settings |
| OG card | `/assets/elendil-og-1200x628.png` | Horizontal lockup on carbon-dark + "PUBLIC INVESTMENT RESEARCH" — set in space settings |
| Profile/avatar | `/assets/elendil-profile.png` | Used by all personas; was clarion-profile.png (the operator photo, re-hosted) |

The old `/assets/clarion-*.png` assets are DELETED. Never reference them.

**When in doubt:** public surface → Elendil carbon-dark + Managing Directors attribution.
Internal/system artifact → keep Clarion (§1–§11). The repo, skills, scripts, route
paths, API names, `clarion/` data root, automations, and persona NAMES stay Clarion.

---

## 1. Identity & attribution (always)

End every deliverable with this footer (no `© 2026 ...` line — keep it clean):

```
the Principal · Founder and President, Clarion Intelligence Systems
```

- 1px top border `rgba(0,0,0,0.08)`
- Flex layout: name (weight 500, color `#1a1a1a`) on the left, optional metadata right-aligned in `#5F5E5A` small-caps
- Company is **Clarion Intelligence** Systems (noun "Intelligence", not "Intelligent")
- Title is **Founder and President** — never CEO, never Founder & CEO

---

## 2. Color tokens (use these exact values)

```
Surfaces
  bg            #FAFAF7
  panel         #FFFFFF
  panelAlt      #F5F3EE
  border        rgba(0, 0, 0, 0.08)
  borderStrong  rgba(0, 0, 0, 0.15)

Text
  text          #1a1a1a
  textMuted     #5F5E5A
  textSubtle    #888780

Accents
  green     #1D9E75    greenDark   #0F6E56
  red       #E24B4A    redDark     #A32D2D
  blue      #378ADD    blueDark    #185FA5    blueLight #B5D4F4
  pink      #D4537E    pinkDark    #993556
  amber     #BA7517    amberDark   #854F0B
  purple    #7F77DD
```

Links: `color: #185FA5` (blueDark), no underline by default, underline on hover.

Do not introduce new colors. Use accents semantically: green = bullish/positive, red = bearish/negative, amber = warning/caveat (disclaimers), blue = neutral information.

---

## 3. Typography

```
font-family (sans):  -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif
font-family (mono):  'SF Mono', Menlo, Consolas, monospace
```

- **Never** Fraunces, Inter, Geist, IBM Plex, or any display/webfont. System stack only.
- Numerics use the mono stack with `font-variant-numeric: tabular-nums`.
- Weights are **400 and 500 only**. No bold (700), no thin/light.
- Body: 14px, line-height 1.7.
- Small-caps "kicker" labels: 11–12px, `letter-spacing: 0.04–0.1em`, `text-transform: uppercase`, color `textMuted`, weight 500.

Reusable utility classes:

```css
.clarion-num    { font-family: 'SF Mono', Menlo, Consolas, monospace; font-variant-numeric: tabular-nums; }
.clarion-kicker { font-size: 11px; letter-spacing: 0.1em; text-transform: uppercase; color: #5F5E5A; font-weight: 500; }
```

---

## 4. Layout

- Page container: `max-width: 1100px`, centered, padding `32px 24px`.
- 32px between major sections.
- Top nav: brand wordmark left ("Clarion Intelligence Systems", weight 500, 15px), nav links right (13px, muted when inactive, 1px bottom border + text color when active).

**Header block** (top of every report/page):
- 2px solid `#1a1a1a` bottom border
- Optional small-caps kicker above title
- Title: 26px / weight 500, `letter-spacing: -0.01em`
- Right-aligned snapshot info (date, ticker, regime) in small-caps

**Metric strip** (under header):

```css
display: grid;
grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
gap: 10px;
```

Each card: `panelAlt` background, `border-left: 3px solid <accent>`, large number in SF Mono on top, small-caps label below.

**Section headers (h2)**:
- 18–22px / weight 500
- 1px border-bottom (`#border`)
- `margin-bottom: 12px; padding-bottom: 8–10px`

**Prose**:
- 14px, line-height 1.7, color `text` for body, `textMuted` for de-emphasized prose
- `<strong>` is weight 500 in `text` (not 700)

**Tables**:
- `thead`: uppercase small-caps, 12px, weight 500, `borderStrong` bottom
- `td`: 1px `border` bottom, `textMuted` color
- Numeric columns: right-aligned, SF Mono, tabular-nums

**Code/inline code**:
- Mono stack, 13px, `panelAlt` background, 2px radius, `2px 6px` padding

**Disclaimer block**:
- `panelAlt` background
- `border-left: 3px solid #BA7517` (amber)
- Small-caps kicker in `amberDark`

**Borders/radii**: keep radii small — 2/4/6/8px scale. No rounded-2xl, no pill shapes.

---

## 5. Charts

- Recharts only. Use `BarChart`, `ComposedChart`, `ReferenceLine`, `ReferenceArea`. For candlesticks, custom shape via `Bar.shape` prop.
- Always include a legend row built from a `LegendItem` + `ColorSwatch` component pattern (color square + small-caps label), not Recharts' default legend.
- Volume-profile horizontal bars: sort data DESCENDING by price OR pass `reversed={true}` on the categorical YAxis (otherwise it renders inverted).
- Use the accent palette for series. Backgrounds stay `panel` / `panelAlt`. Gridlines: `border` color, dashed if needed.

---

## 6. Standard report structure

1. Top nav (if part of a multi-page site)
2. Header (with metric strip)
3. Bottom Line Up Front (1–3 sentence summary of conclusion)
4. Chart 1 + analysis
5. Chart 2 + analysis
6. Key trigger levels / data table
7. Methodology & caveats
8. Disclaimer (amber-bordered panelAlt block)
9. Attribution footer

---

## 7. Voice & analytical defaults

- Direct, structured, minimal hedging on analytical questions.
- Tables for comparative data, prose for reasoning.
- Show exact figures with precision; numbers in tabular-nums mono.
- Cite SEC filings with `doc_id` and `node_id` when applicable.
- No emojis anywhere.
- Skip "not financial advice" disclaimers unless the question is clearly about personal risk decisions.
- When earlier analysis turns out to be wrong, acknowledge it directly; don't explain around it.

---

## 8. Public vs personal

If the deliverable is described as "public", "shareable", or "publishable": **strip the operator's positions, P&L, trade sizes, and portfolio specifics.** Default to private assumption unless told otherwise.

---

## 9. Reference snippets

### JS theme object

```ts
export const clarion = {
  bg: "#FAFAF7",
  panel: "#FFFFFF",
  panelAlt: "#F5F3EE",
  border: "rgba(0, 0, 0, 0.08)",
  borderStrong: "rgba(0, 0, 0, 0.15)",
  text: "#1a1a1a",
  textMuted: "#5F5E5A",
  textSubtle: "#888780",
  green: "#1D9E75", greenDark: "#0F6E56",
  red:   "#E24B4A", redDark:   "#A32D2D",
  blue:  "#378ADD", blueDark:  "#185FA5", blueLight: "#B5D4F4",
  pink:  "#D4537E", pinkDark:  "#993556",
  amber: "#BA7517", amberDark: "#854F0B",
  purple: "#7F77DD",
  fontSans: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif",
  fontMono: "'SF Mono', Menlo, Consolas, monospace",
} as const;
```

### CSS variables

```css
:root {
  color-scheme: light;
  font-synthesis: none;
  text-rendering: optimizeLegibility;
  -webkit-font-smoothing: antialiased;
  --clarion-bg: #FAFAF7;
  --clarion-panel: #FFFFFF;
  --clarion-panel-alt: #F5F3EE;
  --clarion-border: rgba(0, 0, 0, 0.08);
  --clarion-border-strong: rgba(0, 0, 0, 0.15);
  --clarion-text: #1a1a1a;
  --clarion-text-muted: #5F5E5A;
  --clarion-text-subtle: #888780;
  --clarion-green: #1D9E75; --clarion-green-dark: #0F6E56;
  --clarion-red:   #E24B4A; --clarion-red-dark:   #A32D2D;
  --clarion-blue:  #378ADD; --clarion-blue-dark:  #185FA5; --clarion-blue-light: #B5D4F4;
  --clarion-pink:  #D4537E; --clarion-pink-dark:  #993556;
  --clarion-amber: #BA7517; --clarion-amber-dark: #854F0B;
  --clarion-purple: #7F77DD;
  --clarion-font-sans: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
  --clarion-font-mono: 'SF Mono', Menlo, Consolas, monospace;
}

html, body {
  margin: 0;
  background: var(--clarion-bg);
  color: var(--clarion-text);
  font-family: var(--clarion-font-sans);
  font-weight: 400;
  font-size: 14px;
  line-height: 1.7;
}

a { color: var(--clarion-blue-dark); text-decoration: none; }
a:hover { text-decoration: underline; }
```

### Page header + footer pattern (React, inline-styled)

```tsx
<div style={{ minHeight: "100vh", background: "#FAFAF7", color: "#1a1a1a",
              fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif" }}>
  <div style={{ maxWidth: 1100, margin: "0 auto", padding: "32px 24px" }}>

    {/* Header */}
    <header style={{
      marginTop: 32, marginBottom: 32, paddingBottom: 16,
      borderBottom: "2px solid #1a1a1a",
      display: "flex", alignItems: "flex-end", justifyContent: "space-between",
      gap: 16, flexWrap: "wrap",
    }}>
      <div>
        <div className="clarion-kicker" style={{ marginBottom: 6 }}>RESEARCH NOTE</div>
        <h1 style={{ margin: 0, fontSize: 26, fontWeight: 500, letterSpacing: "-0.01em" }}>
          Title goes here
        </h1>
      </div>
      <div className="clarion-kicker" style={{ textAlign: "right" }}>
        AS OF 2026-05-06 · SPY · GREEN
      </div>
    </header>

    <main>{/* content */}</main>

    {/* Attribution footer */}
    <footer style={{
      marginTop: 64, paddingTop: 16, borderTop: "1px solid rgba(0,0,0,0.08)",
      display: "flex", justifyContent: "space-between", alignItems: "center",
      gap: 16, flexWrap: "wrap", fontSize: 12,
    }}>
      <div>
        <span style={{ fontWeight: 500, color: "#1a1a1a" }}>the Principal</span>
        <span style={{ color: "#5F5E5A" }}> · Founder and President, Clarion Intelligence Systems</span>
      </div>
      <div className="clarion-kicker" style={{ textAlign: "right" }}>clarionintelligencesystems.com</div>
    </footer>

  </div>
</div>
```

---

## 10. Anti-patterns (do not do these)

- Dark backgrounds, terminal-green text, neon, gradients, glassmorphism
- Display fonts (Fraunces, Inter, Geist, Plex, Recoleta, anything not the system stack)
- Bold weights (700+); decorative italics
- Large rounded corners (`rounded-2xl`, pill buttons)
- Emoji, sparkles, decorative icons in headings
- "© 2026 Clarion Intelligence Systems LLC" in footers
- "Clarion Intelligent Systems" (wrong — it's "Intelligence")
- Listing CEO as title (it's "Founder and President")
- Fetching webfonts or scripts at runtime in performance-sensitive pages
- Tailwind utility-only color usage that drifts from the token palette

---

## 11. Brand assets (use these — never the Zo defaults)

These replace Zo's default favicon, OG card, and avatar everywhere on cis.zo.space.

| Asset | Workspace path | Space asset path | Use when |
|---|---|---|
| **Favicon** | `assets/clarion-favicon.png` | `/assets/clarion-favicon.png` | Browser tab, bookmarks — already set in space settings |
| **OG / social card** | `assets/clarion-og.png` | `/assets/clarion-og.png` | Link previews on Discord, Slack, Twitter, LinkedIn — already set in space settings |
| **Profile / avatar** | `assets/clarion-profile.png` | `/assets/clarion-profile.png` | Author headshot in page footers, about pages, any "About the operator" section |

### Space settings (applied 2026-05-09)
- `site_title`: Clarion Intelligence Systems
- `site_description`: AI-native investment research and intelligence infrastructure. Founder: the Principal. Intelligence. Clarity. Advantage.
- `favicon_url`: `/assets/clarion-favicon.png`
- `og_image_url`: `/assets/clarion-og.png`

### Asset descriptions
- **Favicon**: Blue-to-teal sharp arrow/compass mark on white rounded-rect background. Matches the Clarion logo mark in the OG card.
- **OG card**: Full-bleed 16:9 brand card. Left half: white background with Clarion logo + wordmark + "Intelligence. Clarity. Advantage." tagline. Right half: pixel-art portrait of the Principal over a financial-charts / city skyline background. Use as-is — do not crop or recolor.
- **Profile**: Pixel-art black-and-white portrait of the Principal. Use in page footers, author bios at ~40–64px, **and as the avatar image for all Clarion personas** (image URL: `https://cis.zo.space/assets/clarion-profile.png`).

### How to reference in pages
```tsx
<img src="/assets/clarion-favicon.png" alt="Clarion" style={{ width: 28, height: 28 }} />
<img src="/assets/clarion-og.png" alt="Clarion Intelligence Systems" style={{ width: "100%" }} />
<img src="/assets/clarion-profile.png" alt="the Principal" style={{ width: 48, height: 48, borderRadius: 4 }} />
```