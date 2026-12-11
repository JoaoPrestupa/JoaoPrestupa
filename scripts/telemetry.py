"""Telemetria da nave: busca números reais na API GraphQL do GitHub e gera
dist/telemetry.svg (pt), dist/telemetry-en.svg e dist/telemetry-es.svg.

Roda no GitHub Actions (ver .github/workflows/space-snake.yml).
Token: TELEMETRY_TOKEN (opcional, um PAT clássico com read:user + repo conta contribuições privadas)
       ou GITHUB_TOKEN (padrão, só dados públicos).
Teste local sem token: python scripts/telemetry.py --demo
"""
import json, os, sys, urllib.request, datetime as dt
from html import escape

API = "https://api.github.com/graphql"
BG, CY, VI, AM, TX, DIM, GR = "#05070f", "#38e1ff", "#7c5cff", "#ffb547", "#e6edf3", "#7d8aa3", "#3fb950"
F = "font-family=\"'JetBrains Mono','SFMono-Regular',Consolas,'DejaVu Sans Mono',monospace\""

TXT = {
    "pt": dict(title="// TELEMETRIA DA NAVE", upd="atualizado em", commits="COMMITS", prs="PULL REQUESTS", issues="ISSUES",
               reviews="CODE REVIEWS", repos="REPOSITÓRIOS", year="CONTRIB. 12 MESES",
               spark="TRAJETÓRIA · ÚLTIMOS 30 DIAS", langs="COMBUSTÍVEL POR LINGUAGEM", since="desde", fmt="%d/%m/%Y"),
    "en": dict(title="// SHIP TELEMETRY", upd="updated", commits="COMMITS", prs="PULL REQUESTS", issues="ISSUES",
               reviews="CODE REVIEWS", repos="REPOSITORIES", year="CONTRIB. 12 MONTHS",
               spark="TRAJECTORY · LAST 30 DAYS", langs="FUEL BY LANGUAGE", since="since", fmt="%Y-%m-%d"),
    "es": dict(title="// TELEMETRÍA DE LA NAVE", upd="actualizado el", commits="COMMITS", prs="PULL REQUESTS", issues="ISSUES",
               reviews="CODE REVIEWS", repos="REPOSITORIOS", year="CONTRIB. 12 MESES",
               spark="TRAYECTORIA · ÚLTIMOS 30 DÍAS", langs="COMBUSTIBLE POR LENGUAJE", since="desde", fmt="%d/%m/%Y"),
}


def gql(token, query, variables):
    req = urllib.request.Request(API, data=json.dumps({"query": query, "variables": variables}).encode(),
                                 headers={"Authorization": f"bearer {token}", "User-Agent": "space-telemetry"})
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if out.get("errors"):
        msgs = "; ".join(e.get("message", "?") for e in out["errors"])[:900]
        if not out.get("data") or not out["data"].get("user"):
            raise RuntimeError(msgs)
        print(f"::warning title=Telemetria (dados parciais)::{msgs}")
    return out["data"]


Q_MAIN = """query($login:String!){ user(login:$login){
  createdAt
  pullRequests{ totalCount } issues{ totalCount }
  contributionsCollection{ contributionYears contributionCalendar{ totalContributions weeks{ contributionDays{ date contributionCount } } } }
}}"""
Q_REPOS = """query($login:String!,$after:String){ user(login:$login){
  repositories(ownerAffiliations:[OWNER, ORGANIZATION_MEMBER, COLLABORATOR], isFork:false, first:100, after:$after){
    totalCount pageInfo{ hasNextPage endCursor }
    nodes{ languages(first:10, orderBy:{field:SIZE, direction:DESC}){ edges{ size node{ name color } } } } } }}"""
Q_YEAR = """query($login:String!,$from:DateTime!,$to:DateTime!){ user(login:$login){
  contributionsCollection(from:$from,to:$to){ totalCommitContributions restrictedContributionsCount totalPullRequestReviewContributions } }}"""


def fetch(login, token):
    u = gql(token, Q_MAIN, {"login": login})["user"]
    commits = reviews = 0
    for y in u["contributionsCollection"]["contributionYears"]:
        c = gql(token, Q_YEAR, {"login": login, "from": f"{y}-01-01T00:00:00Z", "to": f"{y}-12-31T23:59:59Z"})["user"]["contributionsCollection"]
        commits += c["totalCommitContributions"]
        reviews += c["totalPullRequestReviewContributions"]
    repos, after, total_repos = [], None, 0
    for _ in range(10):
        try:
            r = gql(token, Q_REPOS, {"login": login, "after": after})["user"]["repositories"]
        except Exception as e:
            print(f"::warning title=Telemetria::falha ao listar repositórios, seguindo com o que já veio: {e}")
            break
        if not r:
            break
        repos += [n for n in r["nodes"] if n]; total_repos = r["totalCount"]
        if not r["pageInfo"]["hasNextPage"]:
            break
        after = r["pageInfo"]["endCursor"]
    langs = {}
    for repo in repos:
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            langs.setdefault(n, [0, e["node"]["color"] or DIM])[0] += e["size"]
    days = [d for w in u["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    return dict(
        created=u["createdAt"][:10], commits=commits, prs=u["pullRequests"]["totalCount"], issues=u["issues"]["totalCount"],
        reviews=reviews, repos=total_repos,
        year_total=u["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        last30=[d["contributionCount"] for d in days[-30:]],
        langs=sorted(([k, v[0], v[1]] for k, v in langs.items()), key=lambda x: -x[1])[:6],
    )


def demo():
    import random
    random.seed(4)
    return dict(created="2022-04-20", commits=1412, prs=37, issues=12, reviews=9, repos=41, year_total=2798,
                last30=[random.choice([0, 0, 1, 2, 3, 5, 8]) for _ in range(30)],
                langs=[["Java", 61, "#b07219"], ["TypeScript", 17, "#3178c6"], ["Python", 9, "#3572A5"],
                       ["JavaScript", 6, "#f1e05a"], ["HTML", 4, "#e34c26"], ["CSS", 3, "#663399"]])


def render(d, lang):
    t = TXT[lang]
    W, H = 1200, 430
    today = dt.date.today().strftime(t["fmt"])
    created = dt.date.fromisoformat(d["created"]).strftime(t["fmt"])
    tiles = [(t["commits"], d["commits"], AM), (t["prs"], d["prs"], CY), (t["issues"], d["issues"], VI),
             (t["reviews"], d["reviews"], GR), (t["repos"], d["repos"], "#ff7ab6"), (t["year"], d["year_total"], "#ffd43b")]
    tw, gap = 178, 14
    out = []
    for i, (lab, val, col) in enumerate(tiles):
        x = 40 + i * (tw + gap)
        out.append(f'''<g transform="translate({x} 78)"><rect width="{tw}" height="104" rx="12" fill="#0b1020" stroke="{col}" stroke-opacity=".45"/>
<text x="16" y="28" fill="{DIM}" font-size="10" letter-spacing="1.5" {F}>{escape(lab)}</text>
<text x="16" y="74" fill="{TX}" font-size="36" font-weight="700" {F}>{f"{val:,}".replace(",", "." if lang != "en" else ",")}</text>
<rect x="16" y="86" width="{tw-32}" height="3" rx="1.5" fill="{col}" opacity=".25"/><rect x="16" y="86" width="0" height="3" rx="1.5" fill="{col}"><animate attributeName="width" from="0" to="{tw-32}" dur="1.6s" begin="{i*.15:.2f}s" fill="freeze"/></rect>
</g>''')
    # sparkline (30 days)
    sx, sy, sw, sh = 40, 236, 640, 150
    vals = d["last30"] or [0]
    mx = max(vals) or 1
    pts = [(sx + i * sw / max(len(vals) - 1, 1), sy + sh - v / mx * (sh - 20)) for i, v in enumerate(vals)]
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = f"M{sx},{sy+sh} L" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f" L{sx+sw},{sy+sh} Z"
    peak = max(range(len(vals)), key=lambda i: vals[i])
    spark = f'''<text x="{sx}" y="{sy-14}" fill="{DIM}" font-size="11" letter-spacing="2" {F}>{escape(t["spark"])}</text>
<g stroke="{DIM}" stroke-opacity=".12">{''.join(f'<line x1="{sx}" x2="{sx+sw}" y1="{sy+k*sh/3:.0f}" y2="{sy+k*sh/3:.0f}"/>' for k in range(4))}</g>
<path d="{area}" fill="url(#ar)"/>
<polyline points="{line}" fill="none" stroke="{CY}" stroke-width="2" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"><animate attributeName="stroke-dashoffset" from="1" to="0" dur="2.4s" fill="freeze"/></polyline>
<circle cx="{pts[peak][0]:.1f}" cy="{pts[peak][1]:.1f}" r="4" fill="{AM}"/><circle cx="{pts[peak][0]:.1f}" cy="{pts[peak][1]:.1f}" r="4" fill="none" stroke="{AM}" class="pu"/>
<text x="{pts[peak][0]:.1f}" y="{pts[peak][1]-12:.1f}" text-anchor="middle" fill="{AM}" font-size="11" {F}>{vals[peak]}</text>
<circle r="3.5" fill="{TX}"><animateMotion dur="6s" repeatCount="indefinite" path="M{line.replace(' ', ' L')}"/></circle>'''
    # languages
    lx, ly, lw = 730, 236, 430
    total = sum(l[1] for l in d["langs"]) or 1
    bar, acc, rows = [], 0, []
    for i, (name, size, col) in enumerate(d["langs"]):
        w = size / total * lw
        bar.append(f'<rect x="{lx+acc:.1f}" y="{ly}" width="{max(w-2,1):.1f}" height="10" rx="3" fill="{col}"/>')
        acc += w
        cxp, cyp = lx + (i % 2) * 215, ly + 40 + (i // 2) * 30
        rows.append(f'<circle cx="{cxp+5}" cy="{cyp-4}" r="5" fill="{col}"/><text x="{cxp+18}" y="{cyp}" fill="{TX}" font-size="13" {F}>{escape(name)} <tspan fill="{DIM}">{size/total*100:.1f}%</tspan></text>')
    langs = f'<text x="{lx}" y="{ly-14}" fill="{DIM}" font-size="11" letter-spacing="2" {F}>{escape(t["langs"])}</text>' + "".join(bar) + "".join(rows)
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>.pu{{animation:pu 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}}@keyframes pu{{0%{{transform:scale(.6);opacity:.9}}100%{{transform:scale(2.6);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><linearGradient id="ar" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{CY}" stop-opacity=".35"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{BG}"/>
<text x="40" y="48" fill="{CY}" font-size="14" letter-spacing="3" {F}>{escape(t["title"])}</text>
<text x="1160" y="48" text-anchor="end" fill="{DIM}" font-size="11" {F}>{escape(t["since"])} {created} · {escape(t["upd"])} {today}</text>
{''.join(out)}{spark}{langs}
</g></svg>'''


def main():
    os.makedirs("dist", exist_ok=True)
    if "--demo" in sys.argv:
        data = demo()
    else:
        pat = os.environ.get("TELEMETRY_TOKEN")
        print("token:", "TELEMETRY_TOKEN (pessoal)" if pat else "GITHUB_TOKEN (padrão, só dados públicos)")
        if not pat:
            print("::warning title=Telemetria::TELEMETRY_TOKEN não configurado; contribuições de organizações privadas não entram")
        try:
            data = fetch(os.environ.get("LOGIN") or os.environ["GITHUB_REPOSITORY_OWNER"], pat or os.environ["GITHUB_TOKEN"])
        except Exception as e:
            print(f"::error title=Telemetria::{str(e)[:900]}")
            raise
    for lang, name in (("pt", "telemetry.svg"), ("en", "telemetry-en.svg"), ("es", "telemetry-es.svg")):
        open(f"dist/{name}", "w", encoding="utf-8").write(render(data, lang))
    print(json.dumps({k: v for k, v in data.items() if k != "last30"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
