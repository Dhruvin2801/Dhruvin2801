"""Regenerates the README artwork: python3 build.py. Edit the text below, rerun, commit."""
import math, random
from pathlib import Path
OUT = Path(__file__).parent / "assets"
THEMES = {
 "light": dict(bg="#FCFBF9", line="#E3DED6", ink="#1C1917", mute="#665F57", soft="#EFEBE4", hot="#C2480A"),
 "dark":  dict(bg="#15181D", line="#30363D", ink="#F0EDE8", mute="#A29C94", soft="#262B32", hot="#F5813F"),
}
W, H = 410, 250

def wrap(w, h, t, css, body, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
<style>text{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif}}{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{t['bg']}" stroke="{t['line']}"/>
{body}</svg>'''

def coldlens(t):
    random.seed(4); s = ""
    for i in range(11):
        for j in range(4):
            x, y = 32+i*34.5+random.uniform(-7,7), 28+j*25+random.uniform(-6,6)
            s += f'<circle class="m" style="animation-delay:{(i+j)*.22:.2f}s" cx="{x:.1f}" cy="{y:.1f}" r="3.2" fill="{t["mute"]}" opacity=".45"/>'
    p = "M48 96C110 20 165 105 220 62S320 28 366 74"
    s += f'<path d="{p}" fill="none" stroke="{t["hot"]}" stroke-width="2.5" stroke-dasharray="7 6" class="r"/>'
    for x, y in ((48,96),(220,62),(366,74)): s += f'<circle cx="{x}" cy="{y}" r="7" fill="{t["bg"]}" stroke="{t["hot"]}" stroke-width="3"/>'
    return "@keyframes m{50%{opacity:1}}.m{animation:m 3.4s ease-in-out infinite}@keyframes r{to{stroke-dashoffset:-52}}.r{animation:r 2.4s linear infinite}", s

def ovip(t):
    random.seed(9); pts = []
    for i in range(75):
        x = 24+i*4.9; amp = 30 if 38 < i < 56 else 5
        pts.append((x, 82-(22 if 38 < i < 56 else 0)+random.uniform(-amp, amp)))
    d = "M"+"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    s = f'<rect class="z" x="212" y="18" width="84" height="104" rx="4" fill="{t["hot"]}" opacity=".14"/>'
    s += f'<text x="220" y="117" font-size="11" fill="{t["hot"]}">crisis</text><text x="28" y="117" font-size="11" fill="{t["mute"]}">calm</text>'
    s += f'<path class="l" pathLength="100" d="{d}" fill="none" stroke="{t["hot"]}" stroke-width="2" stroke-linejoin="round"/>'
    return "@keyframes l{0%{stroke-dashoffset:100}55%,100%{stroke-dashoffset:0}}.l{stroke-dasharray:100;animation:l 7s ease-in-out infinite}@keyframes z{0%,28%{opacity:0}42%,100%{opacity:.14}}.z{animation:z 7s infinite}", s

def ev(t):
    s = ""
    for i, w in enumerate((300, 252, 214, 160, 96)):
        y = 22+i*21
        s += f'<rect x="24" y="{y}" width="340" height="13" rx="3" fill="{t["soft"]}"/><rect class="b" style="animation-delay:{i*.18:.2f}s" x="24" y="{y}" width="{w}" height="13" rx="3" fill="{t["hot"]}" opacity="{1-i*.16:.2f}"/>'
    s += f'<path d="M384 52l-9 20h8l-4 18 13-24h-8l5-14z" fill="{t["hot"]}" class="v"/>'
    return "@keyframes b{0%{transform:scaleX(0)}30%,100%{transform:scaleX(1)}}.b{transform-origin:24px 0;animation:b 6s cubic-bezier(.2,.8,.2,1) infinite}@keyframes v{50%{opacity:.35}}.v{animation:v 1.5s infinite}", s

def akeno(t):
    # a turning globe, the crowd it asks, and the counted split of their answers
    s = f'<circle cx="86" cy="69" r="48" fill="{t["hot"]}" fill-opacity=".1" stroke="{t["hot"]}" stroke-width="2.2"/><path d="M38 69H134M45 45H127M45 93H127" stroke="{t["hot"]}" stroke-width="1.3" opacity=".6"/>'
    for i in range(4):
        s += f'<ellipse class="g" style="animation-delay:{-i*1.5:.1f}s" cx="86" cy="69" rx="48" ry="48" fill="none" stroke="{t["hot"]}" stroke-width="1.3" vector-effect="non-scaling-stroke"/>'
    s += f'<path d="M144 69h30" stroke="{t["mute"]}" stroke-width="2" stroke-dasharray="4 5" class="r"/>'
    random.seed(7)
    for i in range(36):
        x, y = 196+(i%12)*16.6, 26+(i//12)*24; yes = random.random() < .62
        s += f'<g class="{"y" if yes else "n"}" style="animation-delay:{(i%12)*.07:.2f}s" fill="{t["hot"] if yes else t["mute"]}"><circle cx="{x:.1f}" cy="{y}" r="3.4"/><path d="M{x-5:.1f} {y+12}a5 6.5 0 0 1 10 0z"/></g>'
    s += f'<rect x="190" y="104" width="194" height="9" rx="3" fill="{t["soft"]}"/><rect class="b" x="190" y="104" width="120" height="9" rx="3" fill="{t["hot"]}"/>'
    return "@keyframes g{from{transform:scaleX(1)}to{transform:scaleX(-1)}}.g{transform-origin:86px 69px;animation:g 6s linear infinite}@keyframes r{to{stroke-dashoffset:-18}}.r{animation:r 1.2s linear infinite}@keyframes y{0%,8%{opacity:.25}22%,100%{opacity:1}}.y,.n{animation:y 7s infinite}@keyframes b{0%,20%{transform:scaleX(0)}40%,100%{transform:scaleX(1)}}.b{transform-origin:190px 0;animation:b 7s ease-out infinite}", s

def wood(t):
    xs = [58, 156, 254, 352]; s = f'<path d="M58 60H352" stroke="{t["line"]}" stroke-width="3"/>'
    s += f'<circle class="k" cx="58" cy="60" r="6" fill="{t["hot"]}"/>'
    for i, (x, n) in enumerate(zip(xs, ("Order","ERP","Workshop","Invoice"))):
        s += f'<rect class="n" style="animation-delay:{i*1.5:.1f}s" x="{x-25}" y="36" width="50" height="48" rx="7" fill="{t["bg"]}" stroke="{t["mute"]}" stroke-width="2"/>'
        ic = ["M-10-10H10V10H-10zM-5-3H5M-5 3H5","M-11-7a11 4 0 0 0 22 0a11 4 0 0 0-22 0V7a11 4 0 0 0 22 0V-7","M-12 10V-3l8 5v-5l8 5v-12h8v20z","M-8-12H8V12l-4-3-4 3-4-3-4 3zM-3-5H3M-3 0H3"][i]
        s += f'<path transform="translate({x} 60)" d="{ic}" fill="none" stroke="{t["ink"]}" stroke-width="1.8" stroke-linejoin="round"/><text x="{x}" y="106" font-size="12" text-anchor="middle" fill="{t["mute"]}">{n}</text>'
    return f"@keyframes k{{to{{transform:translateX(294px)}}}}.k{{animation:k 6s linear infinite}}@keyframes n{{0%,14%{{stroke:{t['hot']}}}24%,100%{{stroke:{t['mute']}}}}}.n{{animation:n 6s infinite}}", s

def twin(t):
    hubs = [(122, 34), (122, 104), (288, 34), (288, 104), (56, 69), (354, 69)]; s = ""
    for x, y in hubs:
        s += f'<path class="r" d="M205 69L{x} {y}" stroke="{t["mute"]}" stroke-width="1.8" stroke-dasharray="4 5"/>'
    for i, (x, y) in enumerate(hubs):
        s += f'<rect x="{x-17}" y="{y-14}" width="34" height="28" rx="4" fill="{t["bg"]}" stroke="{t["mute"]}" stroke-width="2"/><rect class="f" style="animation-delay:{-i*.9:.1f}s;transform-origin:{x}px {y+10}px" x="{x-13}" y="{y-10}" width="26" height="20" rx="2" fill="{t["hot"]}" opacity=".75"/>'
    s += f'<circle cx="205" cy="69" r="19" fill="{t["bg"]}" stroke="{t["hot"]}" stroke-width="2.5"/><path d="M196 74v-10l9-5 9 5v10l-9 5zM196 64l9 5 9-5M205 69v10" fill="none" stroke="{t["hot"]}" stroke-width="1.8" stroke-linejoin="round"/>'
    return "@keyframes r{to{stroke-dashoffset:-18}}.r{animation:r 1.2s linear infinite}@keyframes f{0%,100%{transform:scaleY(1)}60%{transform:scaleY(.2)}}.f{animation:f 5s ease-in-out infinite}", s

CARDS = [
 ("akeno", akeno, "Akeno", ("Ask a question on a globe and a crowd", "of simulated people answers it."), "Vue, CesiumJS, Python"),
 ("ovip", ovip, "OVIP: Oil Volatility", ("Spots calm and crisis regimes in oil", "markets and forecasts volatility."), "Python, scikit-learn"),
 ("globalcharge", ev, "GlobalCharge EV Strategy", ("Ranks EV markets by resilience for a", "$100M capital-allocation case."), "Jupyter Notebook, Random Forest"),
 ("coldlens", coldlens, "ColdLens", ("Where cold storage pays, from 1.42M", "government market-day records."), "Python, Streamlit"),
 ("shivalik", wood, "Shivalik Woodcraft ERP", ("Cloud ERP prototype for a hypothetical", "14-person home-décor workshop."), "Python, n8n, Docker"),
 ("digital-twin", twin, "Supply Chain Digital Twin", ("Simulates stock across service centres", "to test local buffer limits."), "Python, Streamlit, Plotly"),
]
OUT.mkdir(exist_ok=True)
for name, t in THEMES.items():
    for slug, art, title, desc, tech in CARDS:
        css, s = art(t)
        s += f'<path d="M1 138H{W-1}" stroke="{t["line"]}"/><text x="24" y="168" font-size="18" font-weight="600" fill="{t["ink"]}">{title}</text>'
        for i, l in enumerate(desc): s += f'<text x="24" y="{190+i*19}" font-size="14" fill="{t["mute"]}">{l}</text>'
        s += f'<text x="24" y="235" font-size="12.5" fill="{t["hot"]}">{tech}</text>'
        (OUT/f"{slug}-{name}.svg").write_text(wrap(W, H, t, css, s, f"{title}. {' '.join(desc)} {tech}."))
    # header: a noisy series that settles into a clear upward line
    random.seed(12); d = "M"+"L".join(f"{440+i*6.2:.1f} {128-i*1.1+random.uniform(-1,1)*46*max(0,1-i/42):.1f}" for i in range(61))
    s = f'<text x="36" y="82" font-size="40" font-weight="700" letter-spacing="-.8" fill="{t["ink"]}">Dhruvin Dungrani</text>'
    s += f'<text x="36" y="118" font-size="17" fill="{t["mute"]}">Ex-product manager turning data into product,</text><text x="36" y="141" font-size="17" fill="{t["mute"]}">pricing and go-to-market decisions.</text>'
    s += f'<text x="36" y="176" font-size="14" fill="{t["hot"]}">MBA, SBM NMIMS Mumbai, 2025–27</text>'
    s += f'<path class="l" pathLength="100" d="{d}" fill="none" stroke="{t["hot"]}" stroke-width="2.5" stroke-linejoin="round"/><circle class="e" cx="812" cy="62" r="6" fill="{t["hot"]}"/>'
    css = "@keyframes l{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}.l{stroke-dasharray:100;animation:l 3s ease-out both}@keyframes e{from{opacity:0}to{opacity:1}}.e{animation:e .5s 2.6s both}"
    (OUT/f"header-{name}.svg").write_text(wrap(840, 210, t, css, s, "Dhruvin Dungrani. Ex-product manager turning data into product, pricing and go-to-market decisions."))
