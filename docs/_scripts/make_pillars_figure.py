"""Draw the ISO 15189 'temple' figure used on the home page.

Run from docs/:  python3 _scripts/make_pillars_figure.py
Writes _static/images/iso15189_pillars.svg
"""
from xml.sax.saxutils import escape

FONT = "Lato, 'Helvetica Neue', Arial, sans-serif"

# Simple line icons, drawn in a 24 x 24 box centred on (0, 0)
ICONS = {
    'doc': '<path d="M-7 -10 H3 L8 -5 V10 H-7 Z" /><path d="M3 -10 V-5 H8" /><path d="M-3 -1 H4 M-3 3 H4 M-3 7 H1" />',
    'person': '<circle cx="0" cy="-5" r="4.5" /><path d="M-9 10 C-9 3 -5 0.5 0 0.5 C5 0.5 9 3 9 10" />',
    'check': '<circle cx="0" cy="0" r="9.5" /><path d="M-4.5 0.5 L-1 4 L5 -3.5" />',
    'search': '<circle cx="-2" cy="-2" r="7" /><path d="M3 3 L9.5 9.5" />',
}
PILLARS = [
    ("#65C27C", "#26753E", "#EDF9EF", 'doc', ["Process", "documentation"],
     ["Every step is written", "down, version controlled", "and followed as written."], "SOP Writing Guide"),
    ("#F4877F", "#9A4541", "#FFF1EF", 'person', ["Training and", "competency"],
     ["Staff are trained and", "assessed before working", "alone, and reassessed", "regularly."], "Competency Guide"),
    ("#6EADFE", "#3164A3", "#EDF6FF", 'check', ["Validation and", "verification"],
     ["Methods are shown to be", "fit for purpose before use,", "and their continued fitness", "is monitored."], "Validation Guide"),
    ("#D7A035", "#855A00", "#FCF4E8", 'search', ["Audit"],
     ["Regular checks confirm", "that what is written down", "is what happens."], "Audit Guide"),
]

W, H = 1000, 572
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">',
     '<title>ISO 15189 as a temple: risk management is the foundation, four pillars hold up accreditable services, and the glossary spans them all</title>',
     '<defs>'
     '<linearGradient id="shaft" x1="0" x2="1" y1="0" y2="0">'
     '<stop offset="0" stop-color="#E6EAEF"/><stop offset="0.18" stop-color="#FFFFFF"/>'
     '<stop offset="0.7" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DDE2E8"/></linearGradient>'
     '<linearGradient id="roof" x1="0" x2="0" y1="0" y2="1">'
     '<stop offset="0" stop-color="#2C3F5E"/><stop offset="1" stop-color="#1F2E46"/></linearGradient>'
     '</defs>',
     f'<rect width="{W}" height="{H}" fill="#fff"/>']

def text(x, y, s, size, fill, weight="normal", anchor="middle", extra=""):
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')

# Roof (pediment) with an inner moulding line
o.append('<polygon points="500,16 958,148 42,148" fill="url(#roof)"/>')
o.append('<polygon points="500,34 900,142 100,142" fill="none" stroke="#FFFFFF" stroke-opacity="0.14" stroke-width="2"/>')
text(500, 96, "ISO 15189", 13, "#82B1E0", "bold", extra='letter-spacing="2"')
text(500, 124, "Accreditable bioinformatics services", 22, "#FFFFFF", "bold")
o.append('<rect x="34" y="148" width="932" height="10" fill="#17233A"/>')

# Entablature: the glossary spans every pillar
o.append('<rect x="52" y="158" width="896" height="42" fill="#F9F2FF"/>')
o.append('<rect x="52" y="196" width="896" height="4" fill="#C592EA"/>')
text(500, 185, "Glossary of Terms: a shared language across every pillar", 16.5, "#774E94", "bold")

# Pillars
pw, gap, x0 = 180, 44, 72
top, bot = 230, 462
for i, (bright, deep, tint, icon, title, desc, guide) in enumerate(PILLARS):
    x = x0 + i * (pw + gap)
    cx = x + pw / 2
    # capital: abacus + echinus
    o.append(f'<rect x="{x-14}" y="208" width="{pw+28}" height="11" rx="2" fill="{bright}"/>')
    o.append(f'<rect x="{x-6}" y="219" width="{pw+12}" height="11" fill="{bright}" fill-opacity="0.55"/>')
    # shaft, shaded like a column
    o.append(f'<rect x="{x}" y="{top}" width="{pw}" height="{bot-top}" fill="url(#shaft)" stroke="#D5DAE1"/>')
    # icon
    o.append(f'<circle cx="{cx}" cy="{top+34}" r="21" fill="{tint}" stroke="{bright}" stroke-width="2"/>')
    o.append(f'<g transform="translate({cx},{top+34})" fill="none" stroke="{deep}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
    y = top + 82
    for line in title:
        text(cx, y, line, 16.5, "#14171C", "bold"); y += 20
    y += 8
    for line in desc:
        text(cx, y, line, 12.8, "#4A505A"); y += 17
    text(cx, bot - 14, guide, 13.5, deep, "bold")
    # base: torus + plinth
    o.append(f'<rect x="{x-6}" y="{bot}" width="{pw+12}" height="9" fill="{bright}" fill-opacity="0.55"/>')
    o.append(f'<rect x="{x-14}" y="{bot+9}" width="{pw+28}" height="11" rx="2" fill="{bright}"/>')

# Foundation: three steps, risk management on the top one
o.append('<rect x="44" y="482" width="912" height="42" fill="#3A4B66"/>')
o.append(f'<text x="500" y="509" font-size="16.5" fill="#D6DEE9" text-anchor="middle"><tspan font-weight="bold" fill="#FFFFFF">Risk management</tspan> underpins every pillar</text>')
o.append('<rect x="26" y="524" width="948" height="16" fill="#2C3D59"/>')
o.append('<rect x="8" y="540" width="984" height="16" rx="3" fill="#22324A"/>')
o.append('</svg>')

with open('_static/images/iso15189_pillars.svg', 'w') as f:
    f.write('\n'.join(o))
print('wrote _static/images/iso15189_pillars.svg')
