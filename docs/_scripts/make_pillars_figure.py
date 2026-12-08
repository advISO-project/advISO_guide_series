"""Draw the ISO 15189 'temple' figure used on the home page.

Run from docs/:  python3 _scripts/make_pillars_figure.py
Writes _static/images/iso15189_pillars.svg
"""
from xml.sax.saxutils import escape

FONT = "Lato, 'Helvetica Neue', Arial, sans-serif"
PILLARS = [
    ("#65C27C", "#26753E", ["Process", "documentation"],
     ["Every step is written", "down, version controlled", "and followed as written."], "SOP Writing Guide"),
    ("#F4877F", "#9A4541", ["Training and", "competency"],
     ["Staff are trained and", "assessed before working", "alone, and reassessed", "regularly."], "Competency Guide"),
    ("#6EADFE", "#3164A3", ["Validation and", "verification"],
     ["Methods are shown to be", "fit for purpose before use,", "and their continued fitness", "is monitored."], "Validation Guide"),
    ("#D7A035", "#855A00", ["Audit"],
     ["Regular checks confirm", "that what is written down", "is what happens."], "Audit Guide"),
]

W, H = 1000, 560
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">',
     '<title>ISO 15189 as a temple: risk management is the foundation, four pillars hold up accreditable services, and the glossary spans them all</title>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']

def text(x, y, s, size, fill, weight="normal", anchor="middle"):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}">{escape(s)}</text>')

# Roof
o.append('<polygon points="500,18 960,150 40,150" fill="#22324A"/>')
text(500, 128, "Accreditable bioinformatics services", 22, "#fff", "bold")
# Lintel: the glossary spans every pillar
o.append('<rect x="56" y="150" width="888" height="44" fill="#F9F2FF" stroke="#C592EA" stroke-width="1.5"/>')
text(500, 178, "Glossary of Terms: a shared language across every pillar", 17, "#774E94", "bold")

# Pillars
pw, gap, x0 = 186, 36, 86
for i, (bright, deep, title, desc, guide) in enumerate(PILLARS):
    x = x0 + i * (pw + gap)
    cx = x + pw / 2
    o.append(f'<rect x="{x-10}" y="204" width="{pw+20}" height="16" rx="3" fill="{bright}"/>')
    o.append(f'<rect x="{x}" y="220" width="{pw}" height="214" fill="#FFFFFF" stroke="#D9DCE1"/>')
    for fx in (x + 8, x + pw - 8):
        o.append(f'<line x1="{fx:.1f}" y1="222" x2="{fx:.1f}" y2="432" stroke="#EEF0F3" stroke-width="2"/>')
    o.append(f'<rect x="{x-10}" y="434" width="{pw+20}" height="16" rx="3" fill="{bright}"/>')
    y = 252
    for line in title:
        text(cx, y, line, 17, "#14171C", "bold"); y += 21
    y += 8
    for line in desc:
        text(cx, y, line, 13, "#404040"); y += 18
    text(cx, 420, guide, 13.5, deep, "bold")

# Foundation
o.append('<rect x="48" y="450" width="904" height="46" fill="#3A4B66"/>')
o.append(f'<text x="500" y="479" font-size="17" fill="#D6DEE9" text-anchor="middle"><tspan font-weight="bold" fill="#fff">Risk management</tspan> underpins every pillar</text>')
o.append('<rect x="28" y="496" width="944" height="20" rx="4" fill="#22324A"/>')
# Series stripe
cols = ["#65C27C", "#D7A035", "#F4877F", "#6EADFE", "#C592EA", "#00C3CC"]
sw = 944 / 6
for i, c in enumerate(cols):
    o.append(f'<rect x="{28 + i*sw:.1f}" y="528" width="{sw:.1f}" height="6" fill="{c}"/>')
o.append('</svg>')

with open('_static/images/iso15189_pillars.svg', 'w') as f:
    f.write('\n'.join(o))
print('wrote _static/images/iso15189_pillars.svg')
