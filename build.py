"""Draws the README artwork into assets/. Needs: pip install fonttools brotli. Run: python3 build.py"""
import base64, io, json, math, random, re
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = Path(__file__).parent
OUT = ROOT / "assets"
DATA = json.loads((ROOT / "source/data.json").read_text())
FONTS = {("S", 500): "schibsted-grotesk-latin-500-normal", ("S", 700): "schibsted-grotesk-latin-700-normal", ("T", 400): "share-tech-mono-latin-400-normal"}
THEME = {"dark": dict(card="#161B22", ink="#F0F3F6", mute="#9AA4AF", hair="#262D36"),
         "light": dict(card="#F3F4F6", ink="#14171A", mute="#59626C", hair="#E1E4E8")}

def fontface(fam, wt, chars):
    f = TTFont(ROOT / f"source/fonts/{FONTS[fam, wt]}.woff2")
    o = subset.Options(); o.flavor = "woff2"; o.layout_features = ["kern"]
    s = subset.Subsetter(o); s.populate(text=chars); s.subset(f)
    b = io.BytesIO(); f.flavor = "woff2"; f.save(b)
    return f'@font-face{{font-family:{fam};font-weight:{wt};src:url(data:font/woff2;base64,{base64.b64encode(b.getvalue()).decode()})}}'

def svg(name, w, h, css, body, label):
    chars = "".join(set(re.sub(r"<[^>]+>", "", body))) + " "
    faces = "".join(fontface(f, n, chars) for f, n in FONTS if f == "S" or 'class="t' in body)
    (OUT / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}"><style>{faces}text{{font-family:S,sans-serif;font-weight:500}}.b{{font-weight:700}}.t{{font-family:T,monospace;font-weight:400}}{css}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>{body}</svg>')

def T(x, y, s, size, fill, cls="", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" class="{cls}" {extra}>{s}</text>'
def R(x, y, w, h, r, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {extra}/>'
def C(x, y, r, fill, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'

# ---------- scenes: each returns (css, body) drawn in its own w x h box ----------
def akeno(w, h):
    A, L = "#FFB454", "#B79CFF"; random.seed(3)
    b = f'<defs><radialGradient id="sky" cx=".3" cy=".5" r=".9"><stop offset="0" stop-color="#241A52"/><stop offset=".55" stop-color="#0E0A24"/><stop offset="1" stop-color="#07050F"/></radialGradient><radialGradient id="sea" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#2B3C8C"/><stop offset=".6" stop-color="#141A4A"/><stop offset="1" stop-color="#090920"/></radialGradient><radialGradient id="halo"><stop offset=".8" stop-color="{L}" stop-opacity=".55"/><stop offset="1" stop-color="{L}" stop-opacity="0"/></radialGradient><radialGradient id="orb" cx=".35" cy=".3"><stop offset="0" stop-color="#F3E8FF"/><stop offset=".35" stop-color="#A46BFF"/><stop offset="1" stop-color="#3A1180"/></radialGradient></defs>'
    b += R(0, 0, w, h, 0, "url(#sky)")
    for _ in range(70): b += C(round(random.uniform(0, w), 1), round(random.uniform(0, h), 1), random.choice((.6, .8, 1.2)), "#fff", f'opacity="{random.uniform(.2, .8):.2f}"')
    gx, gy, k = 232, h/2+8, 1.06
    b += C(gx, gy, 186, "url(#halo)") + C(gx, gy, 150*k, "url(#sea)", f'stroke="{L}" stroke-opacity=".55"')
    b += f'<g transform="translate({gx} {gy}) scale({k})">'
    for lo, hi, op in ((0, .35, .3), (.35, .7, .55), (.7, 1.01, .85)):
        b += f'<path d="{"".join(f"M{x} {y}h0" for x, y, d in DATA["globe"] if lo <= d < hi)}" stroke="#8FA2F2" stroke-opacity="{op}" stroke-width="3" stroke-linecap="round"/>'
    groups = [[] for _ in range(6)]
    for x, y in DATA["india"]: groups[min(5, int(math.hypot(x+3, y+16)/7))].append((x, y))
    for i, g in enumerate(groups):
        b += f'<path class="in" style="animation-delay:{i*.16:.2f}s" d="{"".join(f"M{x} {y}h0" for x, y in g)}" stroke="{A}" stroke-width="2.9" stroke-linecap="round"/>'
    b += f'<circle class="pg" cx="-3" cy="-10" r="40" fill="none" stroke="{A}" stroke-width="1.6"/><circle class="pg" style="animation-delay:2s" cx="-3" cy="-10" r="40" fill="none" stroke="{A}" stroke-width="1.6"/></g>'
    px, py, pw = 468, 34, 326
    b += R(px, py, pw, 232, 16, "#120D2B", f'fill-opacity=".88" stroke="{L}" stroke-opacity=".35"')
    b += R(px+20, py+20, 142, 24, 6, A, 'fill-opacity=".18"') + T(px+30, py+37, "Simulated example", 13, A, "b")
    b += T(px+20, py+75, "Would you pay more for", 19, "#fff", "b") + T(px+20, py+99, "same-day delivery?", 19, "#fff", "b")
    for i, (n, f, c) in enumerate((("Yes", .46, A), ("Only sometimes", .33, L), ("No", .21, "#6F7BD9"))):
        y = py+126+i*34
        b += T(px+20, y+4, n, 14, "#D9D3F2") + T(px+pw-20, y+4, f"{round(f*100)}%", 14, "#fff", "b", 'text-anchor="end"')
        b += R(px+20, y+11, pw-40, 7, 3.5, "#fff", 'fill-opacity=".1"') + R(px+20, y+11, round((pw-40)*f), 7, 3.5, c, f'class="gr" style="transform-origin:{px+20}px 0;animation-delay:{i*.18:.2f}s"')
    b += R(px, 282, pw, 44, 22, "#1A1438", f'stroke="{L}" stroke-opacity=".35"') + T(px+22, 309, "Ask the crowd", 15, "#A9A0CF") + C(px+pw-22, 304, 24, L, 'class="gl" opacity=".3"') + C(px+pw-22, 304, 16, "url(#orb)")
    css = "@keyframes in{0%{opacity:.35}18%,70%{opacity:1}100%{opacity:.35}}.in{animation:in 5s ease-in-out infinite}@keyframes pg{from{transform:scale(.2);opacity:.9}to{transform:scale(1.9);opacity:0}}.pg{transform-origin:-3px -10px;animation:pg 4s ease-out infinite}@keyframes gr{0%{transform:scaleX(0)}16%,100%{transform:scaleX(1)}}.gr{animation:gr 9s cubic-bezier(.2,.8,.2,1) infinite}@keyframes gl{50%{opacity:.6}}.gl{animation:gl 3s infinite}"
    return css, b

def ovip(w, h):
    G = "#1BFF6B"; v = DATA["vol"]
    b = f'<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{G}" stop-opacity=".5"/><stop offset="1" stop-color="{G}" stop-opacity="0"/></linearGradient><pattern id="g" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="{G}" stroke-opacity=".12"/></pattern><pattern id="s" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 1h4" stroke="#000" stroke-opacity=".28"/></pattern><filter id="f" x="-10%" y="-30%" width="120%" height="160%"><feGaussianBlur stdDeviation="3.5"/></filter></defs>'
    b += R(0, 0, w, h, 0, "#020A05") + R(0, 0, w, h, 0, "url(#g)")
    b += T(20, 38, "OIL VOLATILITY", 25, G, "t") + T(20, 60, "2000 to 2025, monthly", 14, G, "t", 'opacity=".7"')
    base, top = 206, 84; X = lambda i: 20+i*(w-40)/(len(v)-1); Y = lambda q: base-(base-top)*math.sqrt(q/2.31)
    d = "".join(f'{"L" if i else "M"}{X(i):.1f} {Y(q):.1f}' for i, (_, q) in enumerate(v))
    b += f'<path d="{d}L{w-20} {base}L20 {base}z" fill="url(#a)"/><path d="{d}" fill="none" stroke="{G}" stroke-width="3" filter="url(#f)" opacity=".8"/><path d="{d}" fill="none" stroke="{G}" stroke-width="1.7" stroke-linejoin="round"/>'
    pk = max(range(len(v)), key=lambda i: v[i][1])
    b += R(round(X(pk)-9), 72, 18, base-72, 2, "#FF3B4E", 'class="cr" fill-opacity=".45"') + T(round(X(pk)-16), 88, "CRISIS: MAY 2020", 14, "#FF6B79", "t", 'text-anchor="end"')
    b += f'<g class="sw"><path d="M20 72V{base}" stroke="#D6FFE4" stroke-width="1.5"/><path d="M20 72V{base}H-24V72z" fill="{G}" opacity=".1"/></g>'
    for i, y in enumerate(("2000", "2008", "2016", "2024")): b += T(round(X(i*96)), 226, y, 13, G, "t", f'opacity=".7" text-anchor="{"start" if not i else "middle"}"')
    b += R(0, 0, w, h, 0, "url(#s)")
    return f"@keyframes sw{{to{{transform:translateX({w-40}px)}}}}.sw{{animation:sw 7s linear infinite}}@keyframes cr{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}.cr{{animation:cr 1.6s infinite}}", b

def ev(w, h):
    K = "#17150A"; b = R(0, 0, w, h, 0, "#FFD21F")
    alias = {"USA": "United States of America", "UK": "United Kingdom"}
    sc = {alias.get(n, n): s for n, s in DATA["ev"]}
    mx, my, k = w/2-2, 100, .72
    pts = lambda ok: "".join(f"M{mx+x*k:.1f} {my+y*k:.1f}h0" for x, y, n in DATA["map"] if ok(n))
    b += f'<path d="{pts(lambda n: n not in sc)}" stroke="{K}" stroke-opacity=".17" stroke-width="3.4" stroke-linecap="round"/>'
    top = [alias.get(n, n) for n, _ in DATA["ev"][:4]]
    for n, q in sc.items():
        if n not in top: b += f'<path d="{pts(lambda m: m == n)}" stroke="{K}" stroke-opacity=".5" stroke-width="3.9" stroke-linecap="round"/>'
    for i, n in enumerate(top):
        p = pts(lambda m: m == n) or f"M{mx+8*k*1.45:.1f} {my-47*k*1.72:.1f}h0"
        b += f'<path class="hi" style="animation-delay:{i*1.5}s" d="{p}" stroke="{K}" stroke-width="4.5" stroke-linecap="round"/>'
    cw = (w-28-3*8)/4
    for i, (n, s) in enumerate(DATA["ev"][:4]):
        x = round(14+i*(cw+8), 1)
        b += R(x, h-60, round(cw, 1), 48, 10, "#fff") + R(x, h-60, round(cw, 1), 48, 10, "#FF5A1F", f'class="on" style="animation-delay:{i*1.5}s"')
        b += T(x+10, h-40, n, 12.5, K) + T(x+10, h-21, round(s), 17, K, "b")
    return "@keyframes hi{0%,24%{stroke:#E63E00;stroke-width:5.6}28%,100%{stroke:#17150A;stroke-width:4.5}}.hi{animation:hi 6s infinite backwards}@keyframes on{0%,24%{opacity:.85}28%,100%{opacity:0}}.on{opacity:0;animation:on 6s infinite}", b

def cold(w, h):
    b = R(0, 0, w, h, 0, "#0F6B4A"); k = 15.4; X = lambda lo: 20+(lo-72.2)*k*.96; Y = lambda la: h-10-(la-7.7)*k
    b += f'<path d="{"".join(f"M{X(a):.1f} {Y(c):.1f}h0" for a, c in DATA["south"])}" stroke="#8FE0BC" stroke-opacity=".3" stroke-width="3.6" stroke-linecap="round"/>'
    hub = dict(nashik=(73.79, 20), hyd=(78.49, 17.39), kur=(78.04, 15.83), blr=(77.59, 12.97), che=(79.91, 13.14))
    for i, (p, q, bend) in enumerate((("hyd", "che", 38), ("blr", "che", -16), ("nashik", "che", 60), ("kur", "che", 14))):
        (x1, y1), (x2, y2) = [(X(a), Y(c)) for a, c in (hub[p], hub[q])]
        pth = f"M{x1:.0f} {y1:.0f}Q{(x1+x2)/2+bend:.0f} {(y1+y2)/2-abs(bend)*.4:.0f} {x2:.0f} {y2:.0f}"
        b += f'<path d="{pth}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="1.6"/><path class="rt" style="animation-delay:{-i*.8:.1f}s" pathLength="100" d="{pth}" fill="none" stroke="#FFE45C" stroke-width="3.4" stroke-linecap="round"/>'
    for a, c in hub.values(): b += C(round(X(a), 1), round(Y(c), 1), 6, "#FFE45C") + C(round(X(a), 1), round(Y(c), 1), 2.6, "#0F6B4A")
    x0 = 238
    for i, (n, t1, t2) in enumerate((("1.42M", "market records", "across six states"), ("22 of 84", "districts pay back", "in all cases tested"))):
        y = 22+i*102
        b += R(x0, y, w-x0-18, 90, 12, "#F2FBF5") + T(x0+16, y+35, n, 25, "#0B4F37", "b") + T(x0+16, y+57, t1, 13, "#2C6B52") + T(x0+16, y+74, t2, 13, "#2C6B52")
    return "@keyframes rt{0%{stroke-dashoffset:14}70%,100%{stroke-dashoffset:-104}}.rt{stroke-dasharray:14 200;animation:rt 3.6s ease-in-out infinite}", b

def wood(w, h):
    b = R(0, 0, w, h, 0, "#E9552B")
    for i in range(9): b += f'<path d="M-10 {i*34-20}C90 {i*34-52} 170 {i*34+36} 262 {i*34-4}S390 {i*34-34} {w+10} {i*34+6}" fill="none" stroke="#B93A15" stroke-opacity=".45" stroke-width="{2+i%3*2}"/>'
    b += R(22, 18, 208, h, 18, "#1D1410") + R(28, 24, 196, h, 13, "#DCEBCB")
    b += '<path d="M28 58V37a13 13 0 0 1 13-13H211a13 13 0 0 1 13 13V58z" fill="#fff"/>' + C(48, 41, 10, "#2F8FE8") + T(48, 45.5, "S", 13, "#fff", "b", 'text-anchor="middle"') + T(65, 46, "Workshop bot", 14, "#1D1410", "b")
    b += R(38, 68, 150, 44, 10, "#fff") + T(48, 87, "Stain and finish, tray", 12.5, "#222") + T(48, 103, "How many are done?", 12.5, "#222")
    b += '<g class="m1">' + R(160, 120, 54, 28, 10, "#C5F0A4") + T(187, 139, "25", 14, "#1B3B0C", "b", 'text-anchor="middle"') + "</g>"
    b += '<g class="m2">' + R(38, 156, 166, 44, 10, "#fff") + T(48, 175, "25 of 50 sent to your", 12.5, "#222") + T(48, 191, "supervisor", 12.5, "#222") + "</g>"
    x0, cw = 248, w-248-18
    b += R(x0, 26, cw, 98, 12, "#FFF6EC") + T(x0+14, 50, "Job card", 13, "#8A5A44") + T(x0+14, 72, "Tray TR-02", 16, "#2A1710", "b") + R(x0+14, 86, cw-28, 9, 4.5, "#F2D9C6") + R(x0+14, 86, (cw-28)/2, 9, 4.5, "#E9552B", f'class="jb" style="transform-origin:{x0+14}px 0"') + T(x0+14, 113, "25 of 50", 12.5, "#8A5A44")
    b += R(x0, 136, cw, 74, 12, "#2A1710") + T(x0+14, 160, "Written to ERP", 13, "#E9C6B0") + f'<g class="m3">{C(x0+24, 184, 9, "#6FD08C")}<path d="M{x0+20} 184l3 3.5 6-7" fill="none" stroke="#12301C" stroke-width="2.2"/>{T(x0+41, 189, "Synced", 14.5, "#fff", "b")}</g>'
    return "@keyframes m1{0%,8%{opacity:0;transform:translateY(8px)}13%,96%{opacity:1;transform:none}100%{opacity:0}}.m1{animation:m1 9s infinite}@keyframes m2{0%,22%{opacity:0;transform:translateY(8px)}27%,96%{opacity:1;transform:none}100%{opacity:0}}.m2{animation:m2 9s infinite}@keyframes jb{0%,30%{transform:scaleX(0)}42%,97%{transform:scaleX(1)}100%{transform:scaleX(0)}}.jb{animation:jb 9s ease-out infinite}@keyframes m3{0%,42%{opacity:0}47%,96%{opacity:1}100%{opacity:0}}.m3{animation:m3 9s infinite}", b

# ---------- frames ----------
def card(slug, scene, title, desc, w, sh, private=False):
    css, s = scene(w-12, sh); h = sh+6+(80 if w < 500 else 78)
    for m, t in THEME.items():
        b = f'<defs><clipPath id="c"><rect width="{w-12}" height="{sh}" rx="11"/></clipPath></defs>' + R(0, 0, w, h, 16, t["card"]) + f'<g transform="translate(6 6)" clip-path="url(#c)">{s}</g>'
        b += T(20, sh+37, title, 20, t["ink"], "b") + T(20, sh+62, desc, 14.5, t["mute"])
        if not private:
            b += f'<path d="M{w-34} {sh+37}l12-12m-9.500 0h9.500v9.500" fill="none" stroke="{t["mute"]}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>'
        svg(f"{slug}-{m}.svg", w, h, css, b, f"{title}: {desc}")

def hero():
    W, H = 836, 264; cols = ["#FFD21F", "#1BFF6B", "#B79CFF", "#E9552B", "#19B37F"]
    for m, t in THEME.items():
        random.seed(21); b = R(0, 0, W, H, 16, t["card"]); n = 22; st = 17
        # a dot-matrix chart that starts uneven and climbs
        for i in range(n):
            hgt = max(1, round(1.5+i*.5+2.2*math.sin(i*.95)*(1-i/n)+random.uniform(-.6, .6))); x = 446+i*st
            for j in range(hgt+1):
                y = H-22-j*st; tip = j == hgt; c = cols[i % 5]
                if m == "light" and c == "#1BFF6B": c = "#12B84C"
                b += C(x, y, 6.2 if tip else round(2+3.2*(j+1)/(hgt+1), 1), c if tip else t["ink"], f'class="{"tp" if tip else "dt"}" style="animation-delay:{i*.06+j*.03:.2f}s" ' + ("" if tip else f'opacity="{.18+.5*(j+1)/(hgt+1):.2f}"'))
        b += T(36, 102, "Dhruvin", 56, t["ink"], "b", 'letter-spacing="-1.500"') + T(36, 158, "Dungrani", 56, t["ink"], "b", 'letter-spacing="-1.500"')
        b += T(38, 199, "Ex-product manager turning data into", 17.5, t["mute"]) + T(38, 222, "product, pricing and market decisions", 17.5, t["mute"])
        svg(f"header-{m}.svg", W, H, "@keyframes in{from{opacity:0;transform:translateY(14px)}}.dt,.tp{animation:in .6s cubic-bezier(.2,.8,.2,1) backwards}", b, "Dhruvin Dungrani. Ex-product manager turning data into product, pricing and market decisions.")

def bar(slug, icon, bg, title, sub, w=836):
    for m, t in THEME.items():
        b = R(0, 0, w, 72, 16, t["card"]) + R(14, 14, 44, 44, 11, bg) + f'<g transform="translate(36 36)">{icon}</g>' + T(74, 33, title, 17, t["ink"], "b") + T(74, 54, sub, 14.5, t["mute"])
        b += f'<path d="M{w-40} 42l12-12m-9.500 0h9.500v9.500" fill="none" stroke="{t["mute"]}" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>'
        svg(f"{slug}-{m}.svg", w, 72, "", b, f"{title}: {sub}")

OUT.mkdir(exist_ok=True)
hero()
card("akeno", akeno, "Akeno", "Ask a question on a globe and a crowd of simulated people answers. Vue, CesiumJS and Python.", 836, 344, private=True)
card("ovip", ovip, "OVIP", "Forecasts oil volatility and flags crisis regimes", 416, 238)
card("globalcharge", ev, "GlobalCharge", "Ranks EV markets for a $100M investment case", 416, 238)
card("coldlens", cold, "ColdLens", "Shows where cold storage pays in southern India", 416, 238)
card("shivalik", wood, "Shivalik Woodcraft", "Cloud ERP prototype run from a chat bot", 416, 238)
S = 'fill="none" stroke-width="2.400" stroke-linejoin="round" stroke-linecap="round"'
bar("website", f'<g {S} stroke="#14171A"><circle r="11"/><ellipse rx="4.800" ry="11"/><path d="M-11 0H11"/></g>', "#FFD21F", "dhruvin-portfolio.vercel.app", "Case studies, resume and contact")
bar("digital-twin", f'<path {S} stroke="#fff" d="M-10 5V-5L0-11 10-5V5L0 11zM-10-5L0 1 10-5M0 1V11"/>', "#3B5BFF", "Supply Chain Digital Twin", "Tests spare-part stock levels across 50 service centres")
