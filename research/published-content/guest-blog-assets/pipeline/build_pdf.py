import re, markdown
from weasyprint import HTML

W = "/home/.z/workspaces/con_BZBJrDmqd85DmpFp"
SRC = "/home/workspace/clarion/projects/content/guest-blog-aspiring-investors-ai-v3.md"
OUT = "/home/workspace/clarion/projects/content/guest-blog-aspiring-investors-ai-v3.pdf"
LOGO = "/home/workspace/Elendil Wash/brand-assets/official/elendil-horizontal-ink.svg"

md = open(SRC).read()
md = md.split("## Investing Advice for the Age of AI", 1)[1]
md = "## Investing Advice for the Age of AI" + md

figures = {
    "You may remember how the years that followed those peaks felt.":
        ("img_cape.png", ""),
    "The date is unknowable. The event is close to certain.":
        ("img_drawdowns.png", ""),
    "by a version of us that wasn't watching a red screen.":
        ("img_limits.png", ""),
    "The checklist took fifteen minutes to write. The mistakes it prevents are measured in thousands.":
        ("img_assist.png", ""),
}
for anchor, (img, cap) in figures.items():
    assert anchor in md, f"anchor missing: {anchor[:50]}"
    cls = " class=\"diagram\"" if img == "img_assist.png" else ""
    md = md.replace(anchor, anchor + f'\n\n<figure{cls}><img src="{W}/{img}"/></figure>\n', 1)

body = markdown.markdown(md, extensions=["extra", "smarty"])
body = body.replace(
    "<p><em>Hint: it starts with cash and a list</em></p>",
    '<p class="deck">Hint: it starts with cash and a list</p>'
)
body = re.sub(
    r"<p><em>(Disclaimer: .*?)</em></p>",
    r'<p class="disclaimer">\1</p>',
    body, flags=re.S
)
# split the closing byline (last <p><strong>...) into a styled footer block
body = body.replace(
    "<p><strong>the Principal · Co-Founder and Managing Director, Elendil Labs · Founder and President, Clarion Intelligence Systems</strong></p>",
    '<div class="byline-band"><span class="byline-name">the Principal</span>'
    '<span class="byline-meta"><span style="white-space:nowrap">Co-Founder &amp; Managing Director, Elendil Labs</span> · '
    '<span style="white-space:nowrap">Founder &amp; President, Clarion Intelligence Systems</span></span></div>'
)

html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Cormorant; src: url("{W}/fonts/Cormorant-SemiBold.ttf"); font-weight: 600; }}
@font-face {{ font-family: Cormorant; src: url("{W}/fonts/Cormorant-Medium.ttf"); font-weight: 500; }}
@font-face {{ font-family: "Source Serif"; src: url("{W}/fonts/SourceSerif4-Regular.ttf"); font-weight: 400; }}
@font-face {{ font-family: "Source Serif"; src: url("{W}/fonts/SourceSerif4-SemiBold.ttf"); font-weight: 600; }}

@page {{
  size: Letter;
  margin: 20mm 19mm 22mm 19mm;
  background: #F4F2EC;
  @bottom-left {{
    content: "the Principal · Elendil Labs";
    font-family: "Source Serif"; font-size: 8pt; color: #5F5E5A;
  }}
  @bottom-right {{
    content: "Guest essay · July 2026 · " counter(page) " / " counter(pages);
    font-family: "Source Serif"; font-size: 8pt; color: #5F5E5A;
    font-variant: small-caps; letter-spacing: 0.06em;
  }}
}}
body {{ font-family: "Source Serif"; font-size: 10.6pt; line-height: 1.62; color: #1F2023; }}
.masthead {{ display: flex; justify-content: space-between; align-items: center;
  border-bottom: 1px solid rgba(0,0,0,0.14); padding-bottom: 5mm; margin-bottom: 8mm; }}
.masthead img {{ height: 9mm; }}
.masthead .kicker {{ font-size: 8.5pt; color: #5F5E5A; font-variant: small-caps; letter-spacing: 0.14em; }}
h2 {{ font-family: Cormorant; font-weight: 600; font-size: 27pt; line-height: 1.12;
  margin: 0 0 2mm 0; letter-spacing: 0.01em; }}
.deck {{ font-size: 11.5pt; color: #5F5E5A; font-style: italic; margin: 0 0 7mm 0; }}
h3 {{ font-family: Cormorant; font-weight: 600; font-size: 17pt; margin: 8mm 0 2.5mm 0;
  page-break-after: avoid; }}
p {{ margin: 0 0 3.2mm 0; text-align: justify; hyphens: auto; }}
a {{ color: #2E4A62; text-decoration: none; border-bottom: 0.5pt solid #2E4A62; }}
strong {{ font-weight: 600; }}
figure {{ margin: 4mm 0 4.5mm 0; page-break-inside: avoid; text-align: center; }}
figure img {{ width: 100%; }}
figure.diagram img {{ width: 88%; }}
ol {{ margin: 0 0 3.2mm 0; padding-left: 5.5mm; }}
ol li {{ margin-bottom: 1.6mm; padding-left: 1.5mm; }}
.byline-band {{ display: flex; justify-content: space-between; align-items: baseline;
  border-top: 1px solid rgba(0,0,0,0.08); margin-top: 7mm; padding-top: 3.5mm; }}
.byline-band .byline-name {{ font-weight: 500; color: #1a1a1a; font-size: 11pt; white-space: nowrap; margin-right: 8mm; }}
.byline-band .byline-meta {{ color: #5F5E5A; font-size: 8.2pt; font-variant: small-caps;
  letter-spacing: 0.05em; text-align: right; }}
hr {{ border: none; border-top: 1px solid rgba(0,0,0,0.10); margin: 4mm 0; }}
.disclaimer {{ font-size: 7.8pt; color: #5F5E5A; line-height: 1.5; text-align: justify;
  margin-top: 4mm; font-style: normal; }}
</style></head><body>
<div class="masthead">
  <img src="{LOGO}"/>
  <div class="kicker">Guest Essay · July 2026</div>
</div>
{body}
</body></html>"""

open(f"{W}/blog.html", "w").write(html)
HTML(f"{W}/blog.html").write_pdf(OUT)
print("PDF written:", OUT)
