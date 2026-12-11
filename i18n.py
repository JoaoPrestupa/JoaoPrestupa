"""Gera assets/en e assets/es a partir dos SVGs em português (assets/*.svg).
Cada linha: (português, inglês, espanhol). Ordem importa: frases longas primeiro."""
import os

T = [
    # header
    ("// TRANSMISSÃO RECEBIDA · SETOR BR · SINAL ESTÁVEL", "// TRANSMISSION RECEIVED · SECTOR BR · SIGNAL STABLE", "// TRANSMISIÓN RECIBIDA · SECTOR BR · SEÑAL ESTABLE"),
    ("&gt; transformando dados brutos em rotas navegáveis", "&gt; turning raw data into navigable routes", "&gt; transformando datos en bruto en rutas navegables"),
    ("STATUS: EM ÓRBITA", "STATUS: IN ORBIT", "ESTADO: EN ÓRBITA"),
    ("COMBUSTÍVEL: CAFÉ + COMMITS", "FUEL: COFFEE + COMMITS", "COMBUSTIBLE: CAFÉ + COMMITS"),
    ("PRÓXIMO DESTINO: AINDA NÃO CARTOGRAFADO ∞", "NEXT DESTINATION: STILL UNCHARTED ∞", "PRÓXIMO DESTINO: AÚN SIN CARTOGRAFIAR ∞"),
    # stack system
    ("// MAPA ESTELAR · SISTEMA TECNOLÓGICO", "// STAR MAP · TECH SYSTEM", "// MAPA ESTELAR · SISTEMA TECNOLÓGICO"),
    ("Java + Python no centro · quanto mais perto, mais presente no dia a dia", "Java + Python at the core · the closer the orbit, the more I use it day to day", "Java + Python en el centro · cuanto más cerca, más presente en el día a día"),
    ("SISTEMA BINÁRIO", "BINARY SYSTEM", "SISTEMA BINARIO"),
    ("· NÚCLEO BACKEND</text>", "· BACKEND CORE</text>", "· NÚCLEO BACKEND</text>"),
    ("· DADOS &amp; IA</text>", "· DATA &amp; AI</text>", "· DATOS E IA</text>"),
    ("· BANCOS &amp; INTEGRAÇÃO</text>", "· DATABASES &amp; INTEGRATION</text>", "· BD E INTEGRACIÓN</text>"),
    ("· INFRA &amp; CI/CD</text>", "· INFRA &amp; CI/CD</text>", "· INFRA Y CI/CD</text>"),
    ("· INTERFACE</text>", "· FRONTEND</text>", "· INTERFAZ</text>"),
    ("LLMs / IA", "LLMs / AI", "LLMs / IA"),
    # flight log
    ("// DIÁRIO DE BORDO · TRAJETÓRIA", "// FLIGHT LOG · TRAJECTORY", "// BITÁCORA · TRAYECTORIA"),
    (">percorrido<", ">completed<", ">recorrido<"),
    (">em rota<", ">en route<", ">en ruta<"),
    (">ADS<", ">DEGREE<", ">GRADO<"),
    (">Análise e Desenv.<", ">Systems Analysis<", ">Análisis y Desarrollo<"),
    (">de Sistemas<", ">&amp; Development<", ">de Sistemas<"),
    (">PÓS · JAVA<", ">POSTGRAD · JAVA<", ">POSGRADO · JAVA<"),
    (">Arquitetura e<", ">Java Architecture<", ">Arquitectura y<"),
    (">Desenvolvimento Java<", ">&amp; Development<", ">Desarrollo Java<"),
    (">PÓS · GESTÃO<", ">POSTGRAD · MGMT<", ">POSGRADO · GESTIÓN<"),
    (">Gestão de Projetos<", ">Project &amp; Process<", ">Gestión de Proyectos<"),
    (">e Processos<", ">Management<", ">y Procesos<"),
    (">próximo módulo<", ">next module<", ">próximo módulo<"),
    ("carregando…", "loading…", "cargando…"),
    # linkedin
    (">ABRIR CANAL NO LINKEDIN<", ">OPEN A CHANNEL ON LINKEDIN<", ">ABRIR CANAL EN LINKEDIN<"),
    # modules
    ("// MÓDULOS DA NAVE · O QUE EU ENTREGO", "// SHIP MODULES · WHAT I DELIVER", "// MÓDULOS DE LA NAVE · LO QUE ENTREGO"),
    (">MÓDULO ", ">MODULE ", ">MÓDULO "),
    ("> OPERACIONAL<", "> OPERATIONAL<", "> OPERATIVO<"),
    ("> EM UPGRADE<", "> UPGRADING<", "> EN MEJORA<"),
    (">DADOS &amp; IA<", ">DATA &amp; AI<", ">DATOS E IA<"),
    (">INTEGRAÇÕES<", ">INTEGRATIONS<", ">INTEGRACIONES<"),
    (">INTERFACES<", ">FRONTEND<", ">INTERFACES<"),
    (">GESTÃO &amp; ÁGIL<", ">MANAGEMENT &amp; AGILE<", ">GESTIÓN Y ÁGIL<"),
    ("APIs REST seguras, testáveis e prontas para escalar", "Secure, testable REST APIs built to scale", "APIs REST seguras, testeables y listas para escalar"),
    ("Pipelines de ingestão, ETL e automações com IA", "Ingestion pipelines, ETL and AI-powered automation", "Pipelines de ingesta, ETL y automatizaciones con IA"),
    ("Sistemas conversando via REST, SOAP e mensageria", "Systems talking through REST, SOAP and messaging", "Sistemas comunicándose vía REST, SOAP y mensajería"),
    ("Do commit ao deploy, com pipelines automatizados", "From commit to deploy, with automated pipelines", "Del commit al deploy, con pipelines automatizados"),
    ("Telas que consomem as próprias APIs, ponta a ponta", "Interfaces that consume my own APIs, end to end", "Pantallas que consumen mis propias APIs, de punta a punta"),
    ("Requisitos bem levantados, entregas em ciclos curtos e time alinhado", "Clear requirements, short delivery cycles and an aligned team", "Requisitos bien definidos, entregas en ciclos cortos y equipo alineado"),
    ("Scrum · Kanban · Jira · Requisitos", "Scrum · Kanban · Jira · Requirements", "Scrum · Kanban · Jira · Requisitos"),
]
FILES = ["header.svg", "stack-system.svg", "flight-log.svg", "modules.svg", "linkedin.svg"]


def run():
    for col, lang in ((1, "en"), (2, "es")):
        os.makedirs(f"assets/{lang}", exist_ok=True)
        for f in FILES:
            s = open(f"assets/{f}", encoding="utf-8").read()
            for row in T:
                s = s.replace(row[0], row[col])
            open(f"assets/{lang}/{f}", "w", encoding="utf-8").write(s)
        # sanity: nothing Portuguese-only left behind
        leftovers = [row[0] for row in T if row[0] != row[col] and any(row[0] in open(f"assets/{lang}/{f}", encoding="utf-8").read() for f in FILES)]
        if leftovers:
            print(lang, "não traduzido:", leftovers)


if __name__ == "__main__":
    run()
