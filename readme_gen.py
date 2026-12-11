"""Gera README.md (pt-BR, padrão), README.en.md e README.es.md a partir do mesmo modelo.
Uso: python readme_gen.py"""
USER = "JoaoPrestupa"
LINKEDIN = "https://www.linkedin.com/in/joao-pedro-prestupa/"

L = {
    "pt": dict(
        file="README.md", assets="./assets",
        alt_header="João Pedro — Backend Engineer · Java/Spring · Python · Data Engineering",
        linkedin="canal_de_comunicação", visits="SINAIS%20RECEBIDOS", route="rota", route_val="data_engineering",
        boot="""> ./boot --perfil joao-pedro
[ OK ] carregando núcleo ............ Java · Spring Boot
[ OK ] acoplando módulo de dados .... Python · SQL · ETL · IA
[ OK ] sistemas de navegação ........ GIS · PostGIS
[ OK ] motores de propulsão ......... Docker · GitHub Actions · AWS · CI/CD
[ OK ] comunicação entre naves ...... REST · SOAP · RabbitMQ
[ OK ] painel de comando ............ React · TypeScript · Tailwind
[ OK ] protocolo de missão .......... Scrum · Kanban · Jira · Requisitos
[ >> ] rota atual: Backend Engineer ──► Data Engineer""",
        h_stack="🪐 Sistema tecnológico", h_log="🧭 Diário de bordo", h_mod="🚀 Módulos da nave",
        h_tel="📡 Telemetria ao vivo", h_snake="☄️ Campo de asteroides (contribuições)",
        t_stats="Telemetria%20da%20nave", t_langs="Combust%C3%ADvel%20por%20linguagem", t_graph="Trajet%C3%B3ria%20de%20commits%20(31%20dias)",
        alt_stack="Stack em órbitas: Java e Python no centro, dados e IA, integração, infra e CI/CD, interface",
        alt_log="Trajetória: ADS, pós em Java, pós em Gestão, AWS Cloud Practitioner e MBA em andamento",
        alt_mod="APIs e backend, dados e IA, integrações, CI/CD e cloud, interfaces, gestão e metodologias ágeis",
        alt_snake="contribuições sendo devoradas",
        footer="// fim da transmissão · <code>ping</code> no LinkedIn para abrir um canal 🛰️",
        locale="pt",
    ),
    "en": dict(
        file="README.en.md", assets="./assets/en",
        alt_header="João Pedro — Backend Engineer · Java/Spring · Python · Data Engineering",
        linkedin="open_a_channel", visits="SIGNALS%20RECEIVED", route="route", route_val="data_engineering",
        boot="""> ./boot --profile joao-pedro
[ OK ] loading core ................. Java · Spring Boot
[ OK ] docking data module .......... Python · SQL · ETL · AI
[ OK ] navigation systems ........... GIS · PostGIS
[ OK ] propulsion engines ........... Docker · GitHub Actions · AWS · CI/CD
[ OK ] ship-to-ship comms ........... REST · SOAP · RabbitMQ
[ OK ] command panel ................ React · TypeScript · Tailwind
[ OK ] mission protocol ............. Scrum · Kanban · Jira · Requirements
[ >> ] current route: Backend Engineer ──► Data Engineer""",
        h_stack="🪐 Tech system", h_log="🧭 Flight log", h_mod="🚀 Ship modules",
        h_tel="📡 Live telemetry", h_snake="☄️ Asteroid field (contributions)",
        t_stats="Ship%20telemetry", t_langs="Fuel%20by%20language", t_graph="Commit%20trajectory%20(31%20days)",
        alt_stack="Stack in orbits: Java and Python at the core, data and AI, integration, infra and CI/CD, frontend",
        alt_log="Trajectory: degree, Java postgrad, management postgrad, AWS Cloud Practitioner and MBA in progress",
        alt_mod="APIs and backend, data and AI, integrations, CI/CD and cloud, frontend, management and agile",
        alt_snake="contributions being eaten",
        footer="// end of transmission · <code>ping</code> me on LinkedIn to open a channel 🛰️",
        locale="en",
    ),
    "es": dict(
        file="README.es.md", assets="./assets/es",
        alt_header="João Pedro — Backend Engineer · Java/Spring · Python · Data Engineering",
        linkedin="abrir_un_canal", visits="SE%C3%91ALES%20RECIBIDAS", route="ruta", route_val="data_engineering",
        boot="""> ./boot --perfil joao-pedro
[ OK ] cargando núcleo .............. Java · Spring Boot
[ OK ] acoplando módulo de datos .... Python · SQL · ETL · IA
[ OK ] sistemas de navegación ....... GIS · PostGIS
[ OK ] motores de propulsión ........ Docker · GitHub Actions · AWS · CI/CD
[ OK ] comunicación entre naves ..... REST · SOAP · RabbitMQ
[ OK ] panel de mando ............... React · TypeScript · Tailwind
[ OK ] protocolo de misión .......... Scrum · Kanban · Jira · Requisitos
[ >> ] ruta actual: Backend Engineer ──► Data Engineer""",
        h_stack="🪐 Sistema tecnológico", h_log="🧭 Bitácora", h_mod="🚀 Módulos de la nave",
        h_tel="📡 Telemetría en vivo", h_snake="☄️ Campo de asteroides (contribuciones)",
        t_stats="Telemetr%C3%ADa%20de%20la%20nave", t_langs="Combustible%20por%20lenguaje", t_graph="Trayectoria%20de%20commits%20(31%20d%C3%ADas)",
        alt_stack="Stack en órbitas: Java y Python en el centro, datos e IA, integración, infra y CI/CD, interfaz",
        alt_log="Trayectoria: grado, posgrado en Java, posgrado en gestión, AWS Cloud Practitioner y MBA en curso",
        alt_mod="APIs y backend, datos e IA, integraciones, CI/CD y cloud, interfaces, gestión y metodologías ágiles",
        alt_snake="contribuciones siendo devoradas",
        footer="// fin de la transmisión · <code>ping</code> en LinkedIn para abrir un canal 🛰️",
        locale="es",
    ),
}

BAR_ITEMS = [("pt", "README.md", "🇧🇷", "Português"), ("en", "README.en.md", "🇺🇸", "English"), ("es", "README.es.md", "🇪🇸", "Español")]


def lang_bar(cur):
    parts = []
    for code, f, flag, name in BAR_ITEMS:
        if code == cur:
            parts.append(f"<b>{flag} {name}</b>")
        else:
            parts.append(f'<a href="./{f}">{flag} {name}</a>')
    return '<p align="center">\n  ' + " &nbsp;·&nbsp; ".join(parts) + "\n</p>"


def render(code):
    t = L[code]
    a = t["assets"]
    return f"""<!-- 🛰️ Perfil "Mission Control" — gerado por readme_gen.py; edite lá e rode de novo -->

{lang_bar(code)}

<p align="center">
  <img src="{a}/header.svg" width="100%" alt="{t['alt_header']}"/>
</p>

<p align="center">
  <a href="{LINKEDIN}"><img src="https://img.shields.io/badge/LinkedIn-{t['linkedin']}-38e1ff?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=05070f"/></a>
  <img src="https://komarev.com/ghpvc/?username={USER}&label={t['visits']}&color=7c5cff&style=for-the-badge"/>
  <img src="https://img.shields.io/badge/{t['route']}-{t['route_val']}-ffd43b?style=for-the-badge&logo=python&logoColor=white&labelColor=05070f"/>
</p>

```txt
{t['boot']}
```

## {t['h_stack']}

<p align="center"><img src="{a}/stack-system.svg" width="100%" alt="{t['alt_stack']}"/></p>

## {t['h_log']}

<p align="center"><img src="{a}/flight-log.svg" width="100%" alt="{t['alt_log']}"/></p>

## {t['h_mod']}

<p align="center"><img src="{a}/modules.svg" width="100%" alt="{t['alt_mod']}"/></p>

## {t['h_tel']}

<p align="center">
  <img height="170" src="https://github-readme-stats.vercel.app/api?username={USER}&show_icons=true&include_all_commits=true&count_private=true&hide_border=true&bg_color=05070f&title_color=38e1ff&icon_color=7c5cff&text_color=e6edf3&locale={t['locale']}&custom_title={t['t_stats']}"/>
  <img height="170" src="https://github-readme-stats.vercel.app/api/top-langs/?username={USER}&layout=compact&langs_count=8&hide_border=true&bg_color=05070f&title_color=38e1ff&text_color=e6edf3&locale={t['locale']}&custom_title={t['t_langs']}"/>
</p>
<p align="center">
  <img src="https://streak-stats.demolab.com?user={USER}&locale={t['locale']}&hide_border=true&background=05070f&ring=7c5cff&fire=ffb547&currStreakLabel=38e1ff&sideLabels=e6edf3&currStreakNum=e6edf3&sideNums=e6edf3&dates=7d8aa3&stroke=1b2335"/>
</p>
<p align="center">
  <img width="100%" src="https://github-readme-activity-graph.vercel.app/graph?username={USER}&bg_color=05070f&color=e6edf3&line=38e1ff&point=7c5cff&area=true&area_color=7c5cff&hide_border=true&custom_title={t['t_graph']}"/>
</p>

## {t['h_snake']}

<p align="center">
  <img width="100%" src="https://raw.githubusercontent.com/{USER}/{USER}/output/space-snake.svg" alt="{t['alt_snake']}"/>
</p>

---

<p align="center">
  <sub>{t['footer']}</sub>
</p>
"""


if __name__ == "__main__":
    for code in L:
        open(L[code]["file"], "w", encoding="utf-8").write(render(code))
        print("gerado", L[code]["file"])
