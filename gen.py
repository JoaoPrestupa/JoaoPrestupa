import random, math
random.seed(7)
F = "font-family=\"'JetBrains Mono','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace\""
BG = "#05070f"; CY = "#38e1ff"; VI = "#7c5cff"; AM = "#ffb547"; TX = "#e6edf3"; DIM = "#7d8aa3"

def stars(w, h, n, cls="tw"):
    out = []
    for i in range(n):
        x, y = random.uniform(0, w), random.uniform(0, h)
        r = random.choice([0.5, 0.7, 0.9, 1.2, 1.6])
        d = random.uniform(2, 6)
        b = random.uniform(0, 5)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff" class="{cls}" style="animation-duration:{d:.1f}s;animation-delay:-{b:.1f}s"/>')
    return "\n".join(out)

STYLE = f"""<style>
.tw{{animation:tw 4s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
.drift{{animation:drift 60s linear infinite}}
@keyframes drift{{from{{transform:translateX(0)}}to{{transform:translateX(-600px)}}}}
.scan{{animation:scan 5s ease-in-out infinite}}
@keyframes scan{{0%,100%{{opacity:.15}}50%{{opacity:.6}}}}
.blink{{animation:bl 1.1s steps(1) infinite}}
@keyframes bl{{50%{{opacity:0}}}}
.type{{clip-path:inset(0 100% 0 0);animation:ty 2.4s steps(30) .4s forwards}}
.type2{{clip-path:inset(0 100% 0 0);animation:ty 2.4s steps(48) 2.6s forwards}}
@keyframes ty{{to{{clip-path:inset(0 0 0 0)}}}}
.pulse{{animation:pu 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes pu{{0%{{transform:scale(.6);opacity:.9}}100%{{transform:scale(2.4);opacity:0}}}}
</style>"""

# ---------- HEADER ----------
W, H = 1200, 380
far = stars(1800, H, 120)
header = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
{STYLE}
<defs>
<radialGradient id="neb" cx="75%" cy="30%" r="60%"><stop offset="0" stop-color="{VI}" stop-opacity=".45"/><stop offset=".5" stop-color="#1b1446" stop-opacity=".35"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<radialGradient id="neb2" cx="10%" cy="90%" r="50%"><stop offset="0" stop-color="{CY}" stop-opacity=".18"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<radialGradient id="pl" cx="35%" cy="35%" r="70%"><stop offset="0" stop-color="#9b8cff"/><stop offset=".55" stop-color="#3b2a9e"/><stop offset="1" stop-color="#0b0820"/></radialGradient>
<linearGradient id="hud" x1="0" x2="1"><stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="{VI}"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="{BG}"/>
<rect width="{W}" height="{H}" fill="url(#neb)"/><rect width="{W}" height="{H}" fill="url(#neb2)"/>
<g class="drift">{far}</g>
<!-- planet + ring -->
<g transform="translate(960 190)">
<ellipse rx="190" ry="38" fill="none" stroke="{CY}" stroke-opacity=".25" stroke-width="1.2" transform="rotate(-14)"/>
<circle r="92" fill="url(#pl)"/>
<circle r="4" fill="{AM}"><animateMotion dur="9s" repeatCount="indefinite" path="M-190 0 A190 38 0 1 0 190 0 A190 38 0 1 0 -190 0" rotate="auto"/></circle>
<g transform="rotate(-14)"><circle r="3" fill="{CY}"><animateMotion dur="14s" repeatCount="indefinite" path="M-150 0 A150 30 0 1 1 150 0 A150 30 0 1 1 -150 0"/></circle></g>
</g>
<!-- HUD frame -->
<g fill="none" stroke="url(#hud)" stroke-width="2" opacity=".9">
<path d="M30 60 V30 H90"/><path d="M1110 30 H1170 V60"/><path d="M30 320 V350 H90"/><path d="M1170 320 V350 H1110"/>
</g>
<line x1="40" x2="700" y1="0" y2="0" stroke="{CY}" stroke-opacity=".4" class="scan"><animate attributeName="y1" values="40;340;40" dur="8s" repeatCount="indefinite"/><animate attributeName="y2" values="40;340;40" dur="8s" repeatCount="indefinite"/></line>
<g {F}>
<text x="70" y="88" fill="{CY}" font-size="14" letter-spacing="3">// TRANSMISSÃO RECEBIDA · SETOR BR · SINAL ESTÁVEL</text>
<g class="type"><text x="70" y="160" fill="{TX}" font-size="50" font-weight="700">João Pedro Prestupa</text></g>
<g class="type2"><text x="70" y="206" fill="{DIM}" font-size="22">Backend Engineer · <tspan fill="{AM}">Java/Spring</tspan> · <tspan fill="#ffd43b">Python</tspan> · <tspan fill="{CY}">Data Engineering</tspan></text></g>
<text x="70" y="250" fill="{TX}" font-size="15" opacity=".8">&gt; transformando dados brutos em rotas navegáveis<tspan class="blink" fill="{CY}"> █</tspan></text>
<g transform="translate(70 290)" font-size="12" fill="{DIM}" letter-spacing="1.5">
<circle cx="5" cy="-4" r="4" fill="#3fb950"/><circle cx="5" cy="-4" r="4" fill="#3fb950" class="pulse"/>
<text x="18" y="0">STATUS: EM ÓRBITA</text>
<text x="196" y="0">COMBUSTÍVEL: CAFÉ + COMMITS</text>
<text x="470" y="0">PRÓXIMO DESTINO: AINDA NÃO CARTOGRAFADO ∞</text>
</g>
</g>
</g>
</svg>"""
open("assets/header.svg", "w", encoding="utf-8").write(header)

# ---------- STACK SYSTEM (orbits) ----------
W, H = 1200, 620
cx, cy = 600, 320
orbits = [
  ("NÚCLEO BACKEND", 145, 26, AM, ["Spring Boot", "JPA", "Security", "REST APIs"]),
  ("DADOS &amp; IA", 210, 40, "#ffd43b", ["Pandas", "SQL", "ETL", "LLMs / IA", "Jupyter"]),
  ("BANCOS &amp; INTEGRAÇÃO", 272, 55, VI, ["PostgreSQL", "PostGIS", "GIS", "RabbitMQ", "SOAP"]),
  ("INFRA &amp; CI/CD", 335, 70, CY, ["Docker", "GH Actions", "AWS", "CI/CD", "Pipelines"]),
  ("INTERFACE", 398, 90, "#ff7ab6", ["React", "TypeScript", "Vite", "Tailwind", "HTML/CSS"]),
]
g = []
for i, (lab, r, dur, col, items) in enumerate(orbits):
    ry = r * 0.45
    g.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{r*1.4:.0f}" ry="{ry:.0f}" fill="none" stroke="{col}" stroke-opacity=".28" stroke-dasharray="2 6"/>')
    rx = r * 1.4
    path = f"M{cx-rx:.0f} {cy} A{rx:.0f} {ry:.0f} 0 1 1 {cx+rx:.0f} {cy} A{rx:.0f} {ry:.0f} 0 1 1 {cx-rx:.0f} {cy}"
    n = len(items)
    for k, it in enumerate(items):
        begin = -dur * k / n
        tw = len(it) * 7.6 + 18
        g.append(f'''<g><animateMotion dur="{dur}s" begin="{begin:.1f}s" repeatCount="indefinite" path="{path}"/>
<circle r="5" fill="{col}"/><circle r="5" fill="{col}" class="pulse"/>
<rect x="9" y="-11" width="{tw:.0f}" height="22" rx="11" fill="{BG}" fill-opacity=".85" stroke="{col}" stroke-opacity=".6"/>
<text x="{9+tw/2:.0f}" y="4" text-anchor="middle" fill="{TX}" font-size="12" {F}>{it}</text></g>''')
legend = []
for i, (lab, r, dur, col, items) in enumerate(orbits):
    legend.append(f'<g transform="translate({[40,262,474,770,1000][i]} 594)"><rect width="14" height="3" y="-5" fill="{col}"/><text x="22" y="0" fill="{DIM}" font-size="12" letter-spacing="1" {F}>O{i+1} · {lab}</text></g>')
system = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
{STYLE}
<defs><radialGradient id="sun" r="50%"><stop offset="0" stop-color="#fff6d8"/><stop offset=".35" stop-color="{AM}"/><stop offset="1" stop-color="#ff6a3d" stop-opacity="0"/></radialGradient><radialGradient id="py" r="50%"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#ffd43b"/><stop offset="1" stop-color="#3776ab" stop-opacity="0"/></radialGradient><radialGradient id="halo" r="50%"><stop offset="0" stop-color="#ffb547" stop-opacity=".25"/><stop offset="1" stop-color="#05070f" stop-opacity="0"/></radialGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="{BG}"/>
{stars(W, H, 90)}
<text x="40" y="50" fill="{CY}" font-size="14" letter-spacing="3" {F}>// MAPA ESTELAR · SISTEMA TECNOLÓGICO</text>
<text x="40" y="74" fill="{DIM}" font-size="12" {F}>Java + Python no centro · quanto mais perto, mais presente no dia a dia</text>
<circle cx="{cx}" cy="{cy}" r="95" fill="url(#halo)"/>
<g><animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="18s" repeatCount="indefinite"/>
<g transform="translate({cx-30} {cy})"><animateTransform attributeName="transform" type="rotate" additive="sum" from="0" to="-360" dur="18s" repeatCount="indefinite"/><circle r="34" fill="url(#sun)"/><circle r="23" fill="#fff3c4"/><text y="4" text-anchor="middle" fill="#3a1d00" font-size="11" font-weight="700" {F}>JAVA</text></g>
<g transform="translate({cx+30} {cy})"><animateTransform attributeName="transform" type="rotate" additive="sum" from="0" to="-360" dur="18s" repeatCount="indefinite"/><circle r="33" fill="url(#py)"/><circle r="23" fill="#e8f1ff"/><text y="4" text-anchor="middle" fill="#13294b" font-size="10" font-weight="700" {F}>PYTHON</text></g>
</g>
<text x="{cx}" y="{cy+6}" text-anchor="middle" fill="{DIM}" font-size="9" letter-spacing="2" opacity="0" {F}>SISTEMA BINÁRIO</text>
{''.join(g)}
{''.join(legend)}
</g></svg>"""
open("assets/stack-system.svg", "w", encoding="utf-8").write(system)

# ---------- FLIGHT LOG (trajectory) ----------
W, H = 1200, 360
wps = [
  (130, 240, "ADS", "Análise e Desenv.", "de Sistemas", CY, True),
  (365, 160, "PÓS · JAVA", "Arquitetura e", "Desenvolvimento Java", VI, True),
  (600, 235, "PÓS · GESTÃO", "Gestão de Projetos", "e Processos", "#3fb950", True),
  (835, 150, "AWS", "Cloud Practitioner", "carregando…", AM, False),
  (1060, 215, "MBA", "próximo módulo", "carregando…", "#ffd43b", False),
]
def curve(pts):
    d = f"M{pts[0][0]} {pts[0][1]}"
    for (x0, y0, *_), (x1, y1, *_) in zip(pts, pts[1:]):
        mx = (x0 + x1) / 2
        d += f" C{mx} {y0} {mx} {y1} {x1} {y1}"
    return d
done, todo = curve(wps[:3]), curve(wps[2:])
nodes = []
for i, (x, y, t, l1, l2, col, ok) in enumerate(wps):
    if ok:
        icon = f'<circle r="10" fill="{BG}" stroke="{col}" stroke-width="2"/><path d="M-4.5 0 L-1.5 3.5 L4.5 -3.5" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle r="7" fill="none" stroke="{col}" class="pulse" style="animation-delay:{i*.5}s"/>'
    else:
        icon = f'''<circle r="12" fill="{BG}" stroke="{col}" stroke-opacity=".25" stroke-width="3"/>
<circle r="12" fill="none" stroke="{col}" stroke-width="3" stroke-linecap="round" stroke-dasharray="18 58"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{1.1+i*.15:.2f}s" repeatCount="indefinite"/></circle>
<circle r="3" fill="{col}"><animate attributeName="opacity" values="1;.2;1" dur="1.2s" repeatCount="indefinite"/></circle>'''
    sub = f'<text y="52" text-anchor="middle" fill="{DIM if ok else col}" font-size="11" {F}>{l2}{"" if ok else ""}</text>'
    nodes.append(f'''<g transform="translate({x} {y})">{icon}
<text y="-42" text-anchor="middle" fill="{DIM}" font-size="10" letter-spacing="2" {F}>WP-{i+1:02d}</text>
<text y="-24" text-anchor="middle" fill="{col}" font-size="13" font-weight="700" letter-spacing="1.5" {F}>{t}</text>
<text y="36" text-anchor="middle" fill="{TX}" font-size="12" {F}>{l1}</text>{sub}</g>''')
flight = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
{STYLE}
<defs><linearGradient id="tr" x1="0" x2="1"><stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="#3fb950"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="{BG}"/>
{stars(W, H, 70)}
<text x="40" y="44" fill="{CY}" font-size="14" letter-spacing="3" {F}>// DIÁRIO DE BORDO · TRAJETÓRIA</text>
<g transform="translate(860 40)" font-size="11" fill="{DIM}" {F}><path d="M0 -4 H24" stroke="url(#tr)" stroke-width="2"/><text x="32" y="0">percorrido</text>
<path d="M120 -4 H144" stroke="{AM}" stroke-width="2" stroke-dasharray="3 5"/><text x="152" y="0">em rota</text></g>
<path d="{done}" fill="none" stroke="url(#tr)" stroke-opacity=".25" stroke-width="10" stroke-linecap="round"/>
<path d="{done}" fill="none" stroke="url(#tr)" stroke-width="2.5"/>
<path d="{todo}" fill="none" stroke="{AM}" stroke-opacity=".7" stroke-width="2" stroke-dasharray="3 7"><animate attributeName="stroke-dashoffset" from="0" to="-100" dur="3s" repeatCount="indefinite"/></path>
{''.join(nodes)}
<g><animateMotion dur="7s" repeatCount="indefinite" rotate="auto" path="{done}"/>
<path d="M10 0 L-8 -6 L-4 0 L-8 6 Z" fill="{TX}"/><path d="M-5 0 L-18 -3 L-18 3 Z" fill="{AM}"><animate attributeName="opacity" values="1;.4;1" dur=".3s" repeatCount="indefinite"/></path></g>
</g></svg>"""
open("assets/flight-log.svg", "w", encoding="utf-8").write(flight)

# ---------- MODULES (what I deliver) ----------
missions = [
  ("APIs &amp; BACKEND", "APIs REST seguras, testáveis e prontas para escalar", "Java · Spring Boot · Security · JPA", AM, "OPERACIONAL"),
  ("DADOS &amp; IA", "Pipelines de ingestão, ETL e automações com IA", "Python · SQL · Pandas · LLMs", "#ffd43b", "EM UPGRADE"),
  ("INTEGRAÇÕES", "Sistemas conversando via REST, SOAP e mensageria", "REST · SOAP · RabbitMQ · PostGIS", VI, "OPERACIONAL"),
  ("CI/CD &amp; CLOUD", "Do commit ao deploy, com pipelines automatizados", "Docker · GitHub Actions · AWS", CY, "OPERACIONAL"),
  ("INTERFACES", "Telas que consomem as próprias APIs, ponta a ponta", "React · TypeScript · Tailwind", "#ff7ab6", "OPERACIONAL"),
  ("GESTÃO &amp; ÁGIL", "Requisitos bem levantados, entregas em ciclos curtos e time alinhado", "Scrum · Kanban · Jira · Requisitos", "#3fb950", "OPERACIONAL"),
]
W, H = 1200, 520
cards = []
for i, (n, desc, st, col, stt) in enumerate(missions):
    x = 40 + (i % 3) * 380
    yy = 80 + (i // 3) * 210
    blink = ' class="blink"' if stt != "OPERACIONAL" else ''
    cards.append(f'''<g transform="translate({x} {yy})">
<rect width="360" height="190" rx="14" fill="#0b1020" stroke="{col}" stroke-opacity=".45"/>
<text x="18" y="38" fill="{DIM}" font-size="10" letter-spacing="2" {F}>MÓDULO {i+1:02d}</text>
<text x="342" y="38" text-anchor="end" fill="{col}" font-size="10" letter-spacing="1" {F}><tspan{blink}>●</tspan> {stt}</text>
<text x="18" y="70" fill="{TX}" font-size="18" font-weight="700" {F}>{n}</text>
<foreignObject x="18" y="84" width="324" height="60"><div xmlns="http://www.w3.org/1999/xhtml" style="color:{TX};opacity:.75;font:13px/1.5 Consolas,monospace">{desc}</div></foreignObject>
<line x1="18" x2="342" y1="148" y2="148" stroke="{col}" stroke-opacity=".25"/>
<foreignObject x="18" y="154" width="324" height="34"><div xmlns="http://www.w3.org/1999/xhtml" style="color:{col};font:11px/1.4 Consolas,monospace">{st}</div></foreignObject>
</g>''')
miss = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
{STYLE}
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>{stars(W, H, 50)}
<text x="40" y="50" fill="{CY}" font-size="14" letter-spacing="3" {F}>// MÓDULOS DA NAVE · O QUE EU ENTREGO</text>
{''.join(cards)}</g></svg>"""
open("assets/modules.svg", "w", encoding="utf-8").write(miss)
# ---------- LINKEDIN CTA ----------
W, H = 560, 96
cta = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
.ring{{animation:rg 2.6s ease-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes rg{{0%{{transform:scale(.7);opacity:.8}}100%{{transform:scale(1.9);opacity:0}}}}
.glow{{animation:gl 3s ease-in-out infinite}}
@keyframes gl{{0%,100%{{opacity:.35}}50%{{opacity:.9}}}}
.arrow{{animation:ar 1.4s ease-in-out infinite}}
@keyframes ar{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(6px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs><linearGradient id="bd" x1="0" x2="1"><stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="{VI}"/></linearGradient>
<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="pill"><rect x="6" y="6" width="{W-12}" height="{H-12}" rx="{(H-12)/2}"/></clipPath></defs>
<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="{(H-6)/2}" fill="none" stroke="url(#bd)" stroke-width="6" class="glow" opacity=".5"/>
<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="{(H-12)/2}" fill="#0a66c2"/>
<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="{(H-12)/2}" fill="none" stroke="url(#bd)" stroke-width="2"/>
<g clip-path="url(#pill)"><rect x="-200" y="0" width="160" height="{H}" fill="url(#sh)" transform="skewX(-20)"><animate attributeName="x" from="-200" to="{W+100}" dur="3.2s" repeatCount="indefinite"/></rect></g>
<g transform="translate(54 48)">
<circle r="24" fill="none" stroke="#fff" stroke-width="2" class="ring"/><circle r="24" fill="none" stroke="#fff" stroke-width="2" class="ring" style="animation-delay:1.3s"/>
<rect x="-20" y="-20" width="40" height="40" rx="8" fill="#fff"/>
<text y="11" text-anchor="middle" fill="#0a66c2" font-size="28" font-weight="700" font-family="Arial,Helvetica,sans-serif">in</text></g>
<g {F}>
<text x="98" y="44" fill="#fff" font-size="20" font-weight="700" letter-spacing="1">ABRIR CANAL NO LINKEDIN</text>
<text x="98" y="68" fill="#d6e9ff" font-size="12">linkedin.com/in/joao-pedro-prestupa</text>
</g>
<g class="arrow"><path d="M{W-62} 48 H{W-38} M{W-48} 38 L{W-38} 48 L{W-48} 58" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>
</svg>"""
open("assets/linkedin.svg", "w", encoding="utf-8").write(cta)

import i18n
i18n.run()
print("ok")
