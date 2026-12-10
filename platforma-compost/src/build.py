#!/usr/bin/env python3
"""Generates the compost-platform page: site plan + section SVGs drawn in metres."""
import math, sys, json

OUT = sys.argv[1]

# ---------------------------------------------------------------- model
def model(st=535028, cd=202536, iz=104490, g=95, dm=30, dT=14, dM=28, months=5):
    hens = st + cd + iz
    M = hens * g / 1e6                      # t/zi dejecții
    d = dm / 100
    s = 0.10                                # paie, t per t dejecții
    r = max(0.0, (0.40 * (1 + s) - d - 0.85 * s) / (0.65 - 0.40))
    straw, rec = s * M, r * M
    mix = M + straw + rec
    dm_fresh = M * d + straw * 0.85
    dm_rec = rec * 0.65
    dm_mix = dm_fresh + dm_rec
    loss = 0.35 * dm_fresh + 0.05 * dm_rec
    dm_t = dm_mix - 0.7 * loss
    after_t = dm_t / 0.52
    dm_end = dm_mix - loss
    after_m = dm_end / 0.65
    product = after_m - rec
    mix_vol = mix / 0.65
    return dict(hens=hens, M=M, straw=straw, rec=rec, mix=mix, dm_mix=dm_mix,
                dm_t=dm_t, after_t=after_t, dm_end=dm_end, after_m=after_m,
                product=product, dm_prod=product * 0.65, mix_vol=mix_vol,
                tun_need=mix_vol * (dT + 4),
                mat_need=(after_t / 0.60 + after_m / 0.55) / 2 * dM,
                store_need=product / 0.55 * months * 30,
                prod_vol=product / 0.55, r=r)

B = model()
CAP = dict(tun=8 * 500, mat=8 * 430, store=9400)

def ro(v, dec=0):
    s = f"{v:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")

def f(v):
    return ("%.2f" % v).rstrip("0").rstrip(".")

# ---------------------------------------------------------------- site plan (units = metres)
P = []
a = P.append

a('<defs>'
  '<pattern id="hatch-bio" width="2.2" height="2.2" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
  '<line x1="0" y1="0" x2="0" y2="2.2" class="hatch-air"/></pattern>'
  '<pattern id="hatch-straw" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(135)">'
  '<line x1="0" y1="0" x2="0" y2="2.6" class="hatch-in"/></pattern>'
  '<marker id="arr-flow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
  '<path d="M0,0 L10,5 L0,10 z" class="arr-flow"/></marker>'
  '<marker id="arr-rec" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
  '<path d="M0,0 L10,5 L0,10 z" class="arr-rec"/></marker>'
  '</defs>')

# ground, gates, platform
a('<rect x="0" y="0" width="130" height="200" class="site"/>')
a('<rect x="9" y="-9" width="7" height="18" class="pad"/>')
a('<rect x="114" y="191" width="7" height="13" class="pad"/>')
a('<rect x="8" y="8" width="114" height="184" class="pad"/>')
a('<rect x="0" y="0" width="130" height="200" class="fence"/>')

# tree belt
def tree(x, y, i):
    r = 2.1 + 0.5 * abs(math.sin(i * 1.7))
    a(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" class="tree"/>')
i = 0
for k in range(21):
    x = 4 + 6.1 * k
    i += 1
    if not (7 < x < 18):
        tree(x, 4, i)
    if not (112 < x < 123):
        tree(x, 196, i + 40)
for k in range(1, 31):
    y = 4 + 6.19 * k
    if y > 191:
        break
    tree(4, y, k + 80)
    tree(126, y, k + 120)

# axis ticks every 10 m, labels every 50 m
for v in range(0, 201, 10):
    L = 1.6 if v % 50 == 0 else 0.8
    a(f'<line x1="{-L}" y1="{v}" x2="0" y2="{v}" class="tick"/>')
    if v % 50 == 0:
        a(f'<text x="-2.4" y="{v + 0.9}" class="t-tick" text-anchor="end">{v}</text>')

def rect(x, y, w, h, cls, extra=""):
    a(f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" class="{cls}"{extra}/>')

def text(x, y, s, cls, anchor="middle", extra=""):
    a(f'<text x="{f(x)}" y="{f(y)}" class="{cls}" text-anchor="{anchor}"{extra}>{s}</text>')

def line(x1, y1, x2, y2, cls):
    a(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" class="{cls}"/>')

# --- north yard
rect(9.5, 9.5, 6, 3.6, "bld z-water")                 # dezinfecție roți N
rect(10.9, 16, 3.2, 18, "bld z-steel")                # cântar N
rect(26, 10, 18, 10, "bld")                           # birouri
rect(50, 10, 16, 8, "bld")                            # atelier
rect(70, 10, 5, 5, "bld")                             # post trafo
rect(92, 10, 20, 30, "bld z-in")                      # șopron paie
rect(92, 10, 20, 30, "hatch", ' fill="url(#hatch-straw)"')

# --- reception hall 52..88 x 44..74
rect(52, 44, 36, 30, "bld z-in")
rect(54, 51, 17, 11, "bld inner")                     # a dejecții
rect(74, 51, 12, 5, "bld inner")                      # c paie tocate
rect(74, 58, 12, 7, "bld inner")                      # b recirculat
rect(58, 65, 10, 6, "bld inner")                      # d amestecător
a('<circle cx="63" cy="68" r="2" class="bld inner"/>')
line(57, 44, 63, 44, "door")
line(66, 44, 72, 44, "door")
line(88, 52, 88, 57, "door")

# --- process building 38..112 x 74..126
rect(38, 74, 4, 52, "bld z-air")                      # coridor tehnic
rect(42, 74, 28, 52, "bld z-hot")                     # tuneluri
rect(70, 74, 14, 52, "bld z-hall")                    # culoar
rect(84, 74, 28, 52, "bld z-mat")                     # maturare
for k in range(8):
    y0 = 74 + 6.5 * k
    if k:
        line(42, y0, 70, y0, "wall")
        line(84, y0, 112, y0, "wall")
    line(70, y0 + 0.8, 70, y0 + 5.7, "door")
    text(44, y0 + 4.2, f"T{k + 1}", "t-bay", "start")
    text(110, y0 + 4.2, f"M{k + 1}", "t-bay", "end")
line(84, 74, 84, 126, "openfront")
line(72, 74, 84, 74, "opening")                       # trecere recepție -> culoar
line(72, 126, 84, 126, "opening")                     # trecere culoar -> depozit

# --- storage hall 42..112 x 126..174
rect(42, 126, 20, 48, "bld z-prodl")                  # rafinare
rect(62, 126, 50, 48, "bld z-prod")                   # depozit
for k in range(1, 5):
    line(62 + 10 * k, 126, 62 + 10 * k, 162, "wall")
line(62, 126, 62, 162, "wall")
line(112, 164, 112, 172, "door")
line(48, 174, 56, 174, "door")
rect(46, 136, 12, 4, "bld inner")                     # sită
text(52, 138.9, "sită", "t-eq")
rect(46, 145, 12, 4, "bld phase2")                    # uscător (faza 2)
text(52, 147.9, "uscător", "t-eq")
rect(46, 154, 12, 4, "bld phase2")                    # granulator (faza 2)
text(52, 156.9, "granulator", "t-eq")
for k in range(3):
    rect(46 + 4.4 * k, 163, 3.2, 3.2, "bld phase2")

# --- air treatment strip
a('<path d="M38,80.5 L22.7,80.5 M24.5,82.3 L24.5,88 M52,71 L40,71 L40,74" class="duct"/>')
rect(32, 77, 5.5, 7, "bld z-air")                     # ventilatoare
a('<circle cx="29.5" cy="80.5" r="1.8" class="bld z-air"/>')
a('<circle cx="24.5" cy="80.5" r="1.8" class="bld z-air"/>')
rect(18, 88, 18, 34, "bld z-air")
rect(18, 88, 18, 34, "hatch", ' fill="url(#hatch-bio)"')
a('<circle cx="23" cy="66" r="3.5" class="bld z-air"/>')
a('<circle cx="31.5" cy="66" r="3.5" class="bld z-air"/>')
rect(19, 53.5, 9, 5, "bld")

# --- water
a('<circle cx="27" cy="134" r="4.2" class="bld z-water buried"/>')
a('<rect x="17" y="146" width="20" height="22" rx="2.5" class="bld z-water"/>')

# --- south gate
rect(115.9, 170, 3.2, 18, "bld z-steel")              # cântar S
rect(114.5, 188.3, 6, 3.4, "bld z-water")             # dezinfecție S

# --- flows
a('<path d="M12.5,-8 L12.5,37 L60,37 L60,45.6" class="flow" marker-end="url(#arr-flow)"/>')
a('<path d="M78,67 L78,84" class="flow" marker-end="url(#arr-flow)"/>')
a('<path d="M76.5,90 L65,90" class="flow" marker-end="url(#arr-flow)"/>')
a('<path d="M65,110 L89,110" class="flow" marker-end="url(#arr-flow)"/>')
a('<path d="M78,116 L78,168 L117.5,168 L117.5,202.5" class="flow" marker-end="url(#arr-flow)"/>')
a('<path d="M81.5,160 L81.5,65.8" class="flow-rec" marker-end="url(#arr-rec)"/>')

# --- labels
text(18.5, -4.6, "INTRARE", "t-zone", "start")
text(18.5, -1.2, "dejecții · paie", "t-sub", "start")
text(111.5, 201.6, "IEȘIRE", "t-zone", "end")
text(111.5, 205, "compost", "t-sub", "end")
text(102, 27.5, "PAIE", "t-zone")
text(102, 31.6, "600 m²", "t-sub")
text(59.5, 48.7, "RECEPȚIE · AMESTEC", "t-zone sm", "start")
for (x, y, s) in [(62.5, 57.6, "a"), (80, 62.6, "b"), (80, 54.6, "c"), (59.6, 69.1, "d")]:
    text(x, y, s, "t-letter")
text(56, 98.4, "TUNELURI", "t-zone")
text(56, 103.4, "14 zile · 55–70 °C", "t-sub")
text(98, 98.4, "MATURARE", "t-zone")
text(98, 103.4, "28 zile · boxe aerate", "t-sub")
a('<text x="73.6" y="103" class="t-sub" text-anchor="middle" transform="rotate(-90 73.6 103)">CULOAR 14 m</text>')
text(50, 131.6, "RAFINARE", "t-zone sm", "start")
text(87, 144, "DEPOZIT COMPOST", "t-zone")
text(87, 148.6, "9.400 m³ · 5 boxe", "t-sub")
a('<text x="28" y="107" class="t-zone" text-anchor="middle" transform="rotate(-90 28 107)">BIOFILTRU</text>')
text(27, 158, "APE PLUVIALE", "t-sub")
text(27, 162, "1.000 m³", "t-sub")

# --- numbered markers
MARK = [(1, 20, 11.4), (2, 20, 25), (3, 35, 15), (4, 58, 14), (5, 102, 19), (6, 55.6, 47.7),
        (7, 56, 91.6), (8, 40, 116), (9, 73.6, 119.6), (10, 98, 91.6), (11, 46, 130.5),
        (12, 87, 136.2), (13, 19.5, 80.5), (14, 27, 93), (15, 32.5, 56), (16, 27, 134),
        (17, 27, 151.5), (18, 109.5, 184), (19, 126, 100)]
for n, x, y in MARK:
    a(f'<g class="mk"><circle cx="{f(x)}" cy="{f(y)}" r="2.7"/><text x="{f(x)}" y="{f(y + 1.08)}" text-anchor="middle">{n}</text></g>')

# --- scale bar + title line
a('<g class="scalebar">'
  '<rect x="0" y="208.6" width="10" height="1.4" class="sb-a"/><rect x="10" y="208.6" width="10" height="1.4" class="sb-b"/>'
  '<rect x="20" y="208.6" width="30" height="1.4" class="sb-a"/>'
  '<text x="0" y="214" class="t-tick" text-anchor="middle">0</text><text x="10" y="214" class="t-tick" text-anchor="middle">10</text>'
  '<text x="20" y="214" class="t-tick" text-anchor="middle">20</text><text x="50" y="214" class="t-tick" text-anchor="middle">50 m</text></g>')
text(108, 213.6, "Teren 130 × 200 m · 2,6 ha", "t-sub", "end")

PLAN = ('<svg class="plan" viewBox="-9 -12 148 230" role="img" '
        'aria-label="Plan de situație la scară: dejecțiile intră prin nord, trec prin recepție, tuneluri și maturare, iar compostul iese prin sud.">'
        + "".join(P) + "</svg>")

# ---------------------------------------------------------------- cross-section
S = []
b = S.append
def sx(x): return 22 + 5.2 * (x - 14)
def sz(z): return 170 - 7.8 * z
def pt(x, z): return f"{f(sx(x))},{f(sz(z))}"

b('<defs>'
  '<pattern id="hatch-bio2" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
  '<line x1="0" y1="0" x2="0" y2="6" class="hatch-air s"/></pattern>'
  '<marker id="arr-air" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
  '<path d="M0,0 L10,5 L0,10 z" class="arr-air"/></marker>'
  '<marker id="arr-ink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse">'
  '<path d="M0,0 L10,5 L0,10 z" class="arr-ink"/></marker>'
  '</defs>')

# ground
b(f'<line x1="8" y1="170" x2="567" y2="170" class="ground"/>')
# biofilter x 15..29
b(f'<rect x="{f(sx(15))}" y="{f(sz(2.0))}" width="{f(sx(29) - sx(15))}" height="{f(sz(0.45) - sz(2.0))}" class="s-fill z-air"/>')
b(f'<rect x="{f(sx(15))}" y="{f(sz(2.0))}" width="{f(sx(29) - sx(15))}" height="{f(sz(0.45) - sz(2.0))}" fill="url(#hatch-bio2)"/>')
b(f'<path d="M{pt(15, 2.4)} L{pt(15, 0)} L{pt(29, 0)} L{pt(29, 2.4)}" class="s-wall"/>')
for x in (18, 22, 26):
    b(f'<path d="M{pt(x, 2.5)} L{pt(x, 4.6)}" class="s-air" marker-end="url(#arr-air)"/>')
b(f'<text x="{f(sx(22))}" y="{f(sz(5.3))}" class="s-t" text-anchor="middle">aer curat</text>')
# scrubber x 31..33.6
b(f'<rect x="{f(sx(31))}" y="{f(sz(8))}" width="{f(sx(33.6) - sx(31))}" height="{f(sz(0) - sz(8))}" rx="4" class="s-fill z-air s-out"/>')
# ducts: tunnel headspace -> fan -> scrubber bottom ; scrubber top -> biofilter plenum
b(f'<path d="M{pt(45, 5.3)} L{pt(35.6, 5.3)} L{pt(35.6, 1.0)} L{pt(33.7, 1.0)}" class="s-air" marker-end="url(#arr-air)"/>')
b(f'<path d="M{pt(32.3, 8)} L{pt(32.3, 8.8)} L{pt(30.1, 8.8)} L{pt(30.1, 0.22)} L{pt(29.1, 0.22)}" class="s-air" marker-end="url(#arr-air)"/>')
# building shell
b(f'<path d="M{pt(38, 0)} L{pt(38, 9)} L{pt(75, 13)} L{pt(112, 9)} L{pt(112, 0)}" class="s-wall"/>')
b(f'<path d="M{pt(41, 9.75)} L{pt(72, 13.1)} M{pt(78, 13.1)} L{pt(109, 9.75)}" class="s-pv"/>')
# tunnel
b(f'<rect x="{f(sx(42.3))}" y="{f(sz(3.35))}" width="{f(sx(69.7) - sx(42.3))}" height="{f(sz(0.35) - sz(3.35))}" class="s-fill z-hot"/>')
b(f'<path d="M{pt(42, 0)} L{pt(42, 6)} L{pt(70, 6)}" class="s-wall"/>')
b(f'<path d="M{pt(70, 0)} L{pt(70, 6)}" class="s-door"/>')
b(f'<path d="M{pt(42.3, 0.35)} L{pt(69.7, 0.35)}" class="s-floor"/>')
for x in (46, 50.5, 55, 59.5, 64, 68):
    b(f'<path d="M{pt(x, 0.45)} L{pt(x, 1.25)}" class="s-up" marker-end="url(#arr-ink)"/>')
for x in (59, 63, 67):
    b(f'<path d="M{pt(x, 6)} L{pt(x, 2.3)}" class="s-probe"/><circle cx="{f(sx(x))}" cy="{f(sz(2.3))}" r="1.8" class="s-probe-dot"/>')
b(f'<text x="{f(sx(57.6))}" y="{f(sz(3.85))}" class="s-t" text-anchor="end">sonde °C</text>')
b(f'<text x="{f(sx(52))}" y="{f(sz(1.75))}" class="s-t b" text-anchor="middle">55–70 °C</text>')
# fan + recirculation in tech corridor
b(f'<circle cx="{f(sx(40))}" cy="{f(sz(1.3))}" r="5.2" class="s-fan"/>')
b(f'<path d="M{f(sx(40) - 3.4)},{f(sz(1.3) - 3.4)} L{f(sx(40) + 3.4)},{f(sz(1.3) + 3.4)} M{f(sx(40) + 3.4)},{f(sz(1.3) - 3.4)} L{f(sx(40) - 3.4)},{f(sz(1.3) + 3.4)}" class="s-fan"/>')
b(f'<path d="M{pt(43.5, 4.3)} L{pt(40, 4.3)} L{pt(40, 2.25)}" class="s-air dash" marker-end="url(#arr-air)"/>')
b(f'<path d="M{pt(40.9, 0.18)} L{pt(44.2, 0.18)}" class="s-air" marker-end="url(#arr-air)"/>')
# hall air -> process air
b(f'<path d="M{pt(81, 7.4)} L{pt(47, 7.4)}" class="s-air dash" marker-end="url(#arr-air)"/>')
b(f'<text x="{f(sx(62))}" y="{f(sz(7.4) - 4)}" class="s-t" text-anchor="middle">aerul halei devine aer de proces</text>')
b(f'<text x="{f(sx(57))}" y="{f(sz(13.3))}" class="s-t" text-anchor="middle">panouri fotovoltaice</text>')
# loader icon (screen units)
lx, ly = sx(77), 170
b(f'<g class="s-loader"><rect x="{f(lx - 10)}" y="{f(ly - 16)}" width="22" height="9" rx="1.5"/>'
  f'<rect x="{f(lx - 1)}" y="{f(ly - 25)}" width="10" height="9" rx="1.5"/>'
  f'<path d="M{f(lx - 10)},{f(ly - 12)} L{f(lx - 19)},{f(ly - 7)} L{f(lx - 26)},{f(ly - 7)} L{f(lx - 24)},{f(ly - 14)}" class="boom"/>'
  f'<circle cx="{f(lx - 5)}" cy="{f(ly - 5)}" r="5"/><circle cx="{f(lx + 8)}" cy="{f(ly - 5)}" r="5"/></g>')
# maturation bay
b(f'<path d="M{pt(85.5, 0.35)} L{pt(89.5, 3.35)} L{pt(111.6, 3.35)} L{pt(111.6, 0.35)} z" class="s-fill z-mat"/>')
b(f'<path d="M{pt(111.8, 0)} L{pt(111.8, 5)}" class="s-wall"/>')
b(f'<path d="M{pt(85, 0.35)} L{pt(111.6, 0.35)}" class="s-floor"/>')
for x in (91, 96, 101, 106, 110):
    b(f'<path d="M{pt(x, 0.45)} L{pt(x, 1.25)}" class="s-up" marker-end="url(#arr-ink)"/>')
b(f'<text x="{f(sx(100.5))}" y="{f(sz(1.75))}" class="s-t b" text-anchor="middle">35–55 °C</text>')
# dimensions below ground
for x in (38, 42, 70, 84, 112):
    b(f'<line x1="{f(sx(x))}" y1="174" x2="{f(sx(x))}" y2="181" class="s-dim"/>')
b(f'<line x1="{f(sx(38))}" y1="177.5" x2="{f(sx(112))}" y2="177.5" class="s-dim"/>')
for x, s in ((40, "4"), (56, "28 m"), (77, "14 m"), (98, "28 m")):
    b(f'<text x="{f(sx(x))}" y="191" class="s-t n" text-anchor="middle">{s}</text>')
for x, s in ((56, "TUNEL ÎNCHIS"), (77, "CULOAR"), (98, "BOXĂ DE MATURARE")):
    b(f'<text x="{f(sx(x))}" y="204" class="s-t z" text-anchor="middle">{s}</text>')
b(f'<text x="{f(sx(22))}" y="191" class="s-t z" text-anchor="middle">BIOFILTRU</text>')
b(f'<text x="{f(sx(31.5))}" y="204" class="s-t z" text-anchor="middle">SCRUBER ACID</text>')

SECTION = ('<svg class="section" viewBox="0 52 575 160" role="img" '
           'aria-label="Secțiune prin hala de proces: aerul este suflat prin pardoseala tunelului, iar aerul evacuat trece prin scruber acid și biofiltru.">'
           + "".join(S) + "</svg>")

# ---------------------------------------------------------------- mass balance rows
rows = [
    ("Dejecții de la ferme", B["M"], B["M"] * 0.30),
    ("Amestec cu paie și recirculat", B["mix"], B["dm_mix"]),
    ("După tuneluri, ziua 14", B["after_t"], B["dm_t"]),
    ("După maturare, ziua 42", B["after_m"], B["dm_end"]),
    ("Compost livrat", B["product"], B["dm_prod"]),
]
mx = max(r[1] for r in rows)
MB, MBT = [], []
for name, tot, dmv in rows:
    w = tot - dmv
    MB.append(
        f'<div class="mb-row"><div class="mb-name">{name}</div>'
        f'<div class="mb-bar"><div class="mb-track" style="--f:{tot / mx:.4f}">'
        f'<span class="mb-seg dm" style="flex:{dmv:.2f} 1 0" tabindex="0" data-tip="{name}: substanță uscată {ro(dmv, 1)} t/zi ({ro(dmv / tot * 100)}%)"></span>'
        f'<span class="mb-seg wa" style="flex:{w:.2f} 1 0" tabindex="0" data-tip="{name}: apă {ro(w, 1)} t/zi ({ro(w / tot * 100)}%)"></span>'
        f'</div><span class="mb-val">{ro(tot)} t</span></div></div>')
    MBT.append(f'<tr><th scope="row">{name}</th><td>{ro(tot, 1)}</td><td>{ro(dmv, 1)}</td><td>{ro(w, 1)}</td><td>{ro(dmv / tot * 100)}%</td></tr>')

# ---------------------------------------------------------------- page
html = open(sys.argv[2], encoding="utf-8").read()
farm = lambda n: n * 95 / 1e6
rep = {
    "@@PLAN@@": PLAN, "@@SECTION@@": SECTION, "@@MB@@": "".join(MB), "@@MBT@@": "".join(MBT),
    "@@M@@": ro(B["M"]), "@@M_AN@@": ro(round(B["M"] * 365, -2)), "@@MIX@@": ro(B["mix"]),
    "@@STRAW@@": ro(B["straw"]), "@@STRAW_AN@@": ro(round(B["straw"] * 365, -2)), "@@REC@@": ro(B["rec"]),
    "@@PROD@@": ro(B["product"]), "@@PROD_AN@@": ro(round(B["product"] * 365, -2)),
    "@@MIXVOL@@": ro(B["mix_vol"]), "@@TUN_NEED@@": ro(round(B["tun_need"], -1)),
    "@@MAT_NEED@@": ro(round(B["mat_need"], -1)), "@@STORE_NEED@@": ro(round(B["store_need"], -1)),
    "@@TUN_RES@@": ro((CAP["tun"] / B["tun_need"] - 1) * 100), "@@MAT_RES@@": ro((CAP["mat"] / B["mat_need"] - 1) * 100),
    "@@STORE_DAYS@@": ro(CAP["store"] / B["prod_vol"]), "@@STORE_MONTHS@@": ro(CAP["store"] / B["prod_vol"] / 30, 1),
    "@@PRODVOL@@": ro(B["prod_vol"]), "@@MATFLOW@@": ro((B["after_t"] / 0.60 + B["after_m"] / 0.55) / 2),
    "@@ST_T@@": ro(farm(535028)), "@@CD_T@@": ro(farm(202536)), "@@IZ_T@@": ro(farm(104490)),
    "@@ST_PCT@@": ro(535028 / B["hens"] * 100),
    "@@CD_TR@@": ro(farm(202536) * 7 / 24), "@@IZ_TR@@": ro(farm(104490) * 7 / 24), "@@ST_TR@@": ro(farm(535028) * 7 / 24),
    "@@N_AN@@": ro(round(B["M"] * 365 * 0.015, -1)), "@@HA@@": ro(round(B["M"] * 365 * 0.015 / 0.170, -2)),
    "@@HENS_MAX@@": ro(round(B["hens"] * CAP["tun"] / B["tun_need"], -4)),
}
for k, v in rep.items():
    if k not in html:
        print("unused", k)
    html = html.replace(k, v)
assert "@@" not in html, html[html.index("@@"):html.index("@@") + 40]
open(OUT, "w", encoding="utf-8").write(html)
print(json.dumps({k: round(v, 2) for k, v in B.items()}, indent=1))
print("bytes", len(html.encode()))
