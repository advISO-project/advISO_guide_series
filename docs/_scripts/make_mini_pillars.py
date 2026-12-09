"""Small ISO 15189 temple for each guide's landing page, with that guide's part highlighted.

Run from docs/:  python3 _scripts/make_mini_pillars.py <sop|competency|validation|audit|glossary|all> <output.svg>
("all" draws every part in its colour; used for the home page on phones.)
"""
import sys

FONT = "Lato, 'Helvetica Neue', Arial, sans-serif"
GREY = ("#DDE1E6", "#9AA1AC", "#F5F6F8")
PILLARS = [  # key, label lines, bright, deep, tint
    ("sop", ["Process", "documentation"], "#65C27C", "#26753E", "#EDF9EF"),
    ("competency", ["Training and", "competency"], "#F4877F", "#9A4541", "#FFF1EF"),
    ("validation", ["Validation and", "verification"], "#6EADFE", "#3164A3", "#EDF6FF"),
    ("audit", ["Audit"], "#D7A035", "#855A00", "#FCF4E8"),
]
GLOSSARY = ("#C592EA", "#774E94", "#F9F2FF")


def make(highlight):
    W, H = 520, 300
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="{FONT}">',
         f'<title>The ISO 15189 temple, with this guide highlighted</title>']
    o.append('<polygon points="260,10 504,82 16,82" fill="#22324A"/>')
    o.append('<text x="260" y="68" font-size="17" font-weight="bold" fill="#fff" text-anchor="middle">ISO 15189</text>')
    o.append('<rect x="12" y="82" width="496" height="6" fill="#17233A"/>')
    gb, gd, gt = GLOSSARY if highlight in ("glossary", "all") else GREY
    o.append(f'<rect x="22" y="88" width="476" height="30" fill="{gt}" stroke="{gb}" stroke-width="{3 if highlight == "glossary" else 1.5 if highlight == "all" else 1}"/>')
    o.append(f'<text x="260" y="108" font-size="14" font-weight="bold" fill="{gd}" text-anchor="middle">Glossary of Terms</text>')
    pw, gap, x0 = 96, 24, 34
    for i, (key, label, b, d, t) in enumerate(PILLARS):
        if key != highlight and highlight != "all":
            b, d, t = GREY
        x = x0 + i * (pw + gap)
        cx = x + pw / 2
        o.append(f'<rect x="{x-7}" y="126" width="{pw+14}" height="9" rx="2" fill="{b}"/>')
        o.append(f'<rect x="{x}" y="135" width="{pw}" height="98" fill="{t}" stroke="{b}" stroke-width="{2.5 if key == highlight else 1.5 if highlight == "all" else 1}"/>')
        y = 184 - (len(label) - 1) * 8
        for line in label:
            o.append(f'<text x="{cx}" y="{y}" font-size="11.5" font-weight="bold" fill="{d}" text-anchor="middle">{line}</text>')
            y += 17
        o.append(f'<rect x="{x-7}" y="233" width="{pw+14}" height="9" rx="2" fill="{b}"/>')
    o.append('<rect x="20" y="242" width="480" height="28" fill="#3A4B66"/>')
    o.append('<text x="260" y="261" font-size="13.5" fill="#D6DEE9" text-anchor="middle"><tspan font-weight="bold" fill="#fff">Risk management</tspan></text>')
    o.append('<rect x="6" y="270" width="508" height="14" rx="3" fill="#22324A"/>')
    o.append('</svg>')
    return '\n'.join(o)


if __name__ == '__main__':
    with open(sys.argv[2], 'w') as f:
        f.write(make(sys.argv[1]))
