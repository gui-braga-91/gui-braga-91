"""Gera os SVGs e o README do perfil. Só biblioteca padrão. Uso: python gerar.py"""
import json, os, re, textwrap, urllib.request
from datetime import date
from html import escape
from pathlib import Path

USER = "gui-braga-91"
LINKEDIN = "https://www.linkedin.com/in/guilherme-alves-braga/"
EMAIL = "g.alvesbraga@gmail.com"
BIO = "QA e Requisitos · SEFAZ/RS · 10+ anos entendendo processos · Testes, homologação e protótipos"
RAIZ = Path(__file__).parent
SAIDA = RAIZ / "assets"
W = 860
PAINEL, BORDA, FUNDO = "#10131c", "#222838", "#0d1117"
TXT, SUAVE = "#e6e9f2", "#7d869c"
ROXO, CIANO, VERDE, ROSA, LARANJA, OURO = "#a78bfa", "#67e8f9", "#7ee787", "#f472b6", "#fb923c", "#facc15"
SANS = "font-family='Segoe UI,Ubuntu,Helvetica,Arial,sans-serif'"
MONO = "font-family='Consolas,Menlo,DejaVu Sans Mono,monospace'"
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()


def svg(nome, w, h, corpo):
    (SAIDA / f"{nome}.svg").write_text(
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{corpo}</svg>", "utf-8")


def t(x, y, texto, tam=14, cor=TXT, fonte=SANS, extra=""):
    return f"<text x='{x}' y='{y}' font-size='{tam}' fill='{cor}' {fonte} {extra}>{escape(str(texto))}</text>"


def r(x, y, w, h, fill, rx=0, extra=""):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' {extra}/>"


def anima(attr, valores, dur, extra=""):
    return f"<animate attributeName='{attr}' values='{valores}' dur='{dur}s' repeatCount='indefinite' {extra}/>"


def grad(i, cores, vertical=False):
    paradas = "".join(f"<stop offset='{o}' stop-color='{c}' stop-opacity='{a}'/>" for o, c, a in cores)
    return f"<linearGradient id='{i}' x1='0' y1='0' x2='{0 if vertical else 1}' y2='{1 if vertical else 0}'>{paradas}</linearGradient>"


def card(x, y, w, h, cor, atraso=0.0, tinta=True, linha=False):
    """Caixa com o fio de luz correndo no topo, na cor da própria caixa."""
    i = f"c{int(x)}_{int(y)}"
    s = (f"<defs>{grad(i+'f', [(0, cor, 0), (.5, cor, 1), (1, cor, 0)])}{grad(i+'t', [(0, cor, .13), (.75, cor, 0)], True)}"
         f"<clipPath id='{i}k'>{r(x, y, w, h, '#fff', 10)}</clipPath></defs>")
    s += r(x, y, w, h, PAINEL, 10, f"stroke='{BORDA}'")
    if tinta:
        s += r(x, y, w, h, f"url(#{i}t)", 10)
    s += f"<g clip-path='url(#{i}k)'>"
    if linha:
        s += r(x, y, w, 2.5, cor)
    s += r(x, y, w, 2, cor, 0, "opacity='.3'")
    s += r(x - w * .55, y, w * .55, 3.5, f"url(#{i}f)")[:-2] + ">" + anima("x", f"{x - w*.55:.0f};{x + w:.0f}", 3.6, f"begin='{atraso}s'") + "</rect></g>"
    return s


def cursor(x, y, cor=ROXO, h=16):
    return r(x, y, 9, h, cor)[:-2] + ">" + anima("opacity", "1;1;0;0", 1.1, "calcMode='discrete'") + "</rect>"


def secao(nome, num, comando, rotulo):
    s = r(1, 6, W - 2, 42, PAINEL, 9, f"stroke='{BORDA}'") + r(1, 14, 3.5, 26, ROXO, 2)
    s += t(22, 32, num, 12, ROXO, MONO, "font-weight='700'")
    s += t(52, 32, "gui@github", 15, VERDE, MONO, "font-weight='700' textLength='84'")
    s += t(137, 32, ":~$", 15, SUAVE, MONO, "textLength='24'")
    larg = len(comando) * 8.4
    s += t(170, 32, comando, 15, TXT, MONO, f"font-weight='700' textLength='{larg:.0f}'") + cursor(176 + larg, 19)
    s += t(W - 24, 31, rotulo, 11, SUAVE, MONO, "text-anchor='end' letter-spacing='3'")
    s += r(1, 60, W - 2, 1, BORDA)
    svg(f"t-{nome}", W, 66, s)


def header():
    frases = ["testando antes que o usuário encontre", "traduzindo regra de negócio em requisito",
              "prototipando telas em HTML, CSS e JavaScript", "validando com IA e conferindo na mão"]
    s = ("<defs>" + grad("fundo", [(0, "#2a1650", 1), (.55, "#10101f", 1), (1, "#0c2430", 1)])
         + grad("nome", [(0, "#f5f3ff", 1), (.45, ROXO, 1), (1, CIANO, 1)]) + "</defs>")
    s += r(1, 1, W - 2, 298, "url(#fundo)", 14, f"stroke='{BORDA}'")
    s += f"<circle cx='44' cy='46' r='4' fill='{VERDE}'>" + anima("opacity", "1;.25;1", 2) + "</circle>"
    s += t(56, 50, f"~/{USER} · online · Novo Hamburgo, RS", 11, SUAVE, MONO, "letter-spacing='1'")
    s += t(40, 116, "Guilherme Braga", 52, "url(#nome)", extra="font-weight='800' textLength='430' lengthAdjust='spacingAndGlyphs'")
    s += r(42, 132, 92, 3, ROXO, 1.5) + r(140, 132, 28, 3, CIANO, 1.5)
    s += t(42, 164, "QA · REQUISITOS · SUSTENTAÇÃO / ADS", 12, ROXO, MONO, "font-weight='700' letter-spacing='2'")
    s += t(44, 201, "›", 20, VERDE, MONO, "font-weight='700'")
    n = len(frases)
    for i, f in enumerate(frases):
        larg, a = len(f) * 8.2, i / n
        kt = [0, a, a + .45 / n, a + .85 / n, a + .99 / n, 1]
        vs = [0, 0, larg, larg, 0, 0]
        chaves = ";".join(f"{k:.4f}" for k in kt)
        s += (f"<clipPath id='d{i}'><rect x='64' y='184' height='24' width='{larg if i == 0 else 0:.0f}'>"
              + anima("width", ";".join(f"{v:.0f}" for v in vs), 4.5 * n, f"keyTimes='{chaves}'") + "</rect></clipPath>")
        s += t(64, 200, f, 15, TXT, MONO, f"textLength='{larg:.0f}' clip-path='url(#d{i})'")
        s += (r(64, 186, 8, 17, VERDE, 0, f"opacity='{1 if i == 0 else 0}'")[:-2] + ">"
              + anima("x", ";".join(f"{66 + v:.0f}" for v in vs), 4.5 * n, f"keyTimes='{chaves}'")
              + anima("opacity", "1;0;0" if i == 0 else "0;1;0;0", 4.5 * n,
                      f"calcMode='discrete' keyTimes='{f'0;{1/n:.4f};1' if i == 0 else f'0;{a:.4f};{a + 1/n - .0001:.4f};1'}'") + "</rect>")
    s += t(42, 240, "TESTES  ·  REQUISITOS  ·  AZURE DEVOPS  ·  SQL  ·  IA", 10, SUAVE, MONO, "letter-spacing='2' xml:space='preserve'")
    jx, jy = 528, 56
    s += r(jx, jy, 298, 196, "#11131f", 10, f"stroke='{BORDA}'") + r(jx, jy, 298, 28, "#1a1d2c", 10) + r(jx, jy + 20, 298, 8, "#1a1d2c")
    for i, c in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        s += f"<circle cx='{jx + 18 + i*16}' cy='{jy + 14}' r='5' fill='{c}'/>"
    s += t(jx + 149, jy + 18, "guilherme.ts", 11, SUAVE, MONO, "text-anchor='middle'")
    linhas = [[("const ", ROSA), ("gui", TXT), (" = {", SUAVE)],
              [("  local: ", CIANO), ('"Novo Hamburgo, RS",', VERDE)],
              [("  estudo: ", CIANO), ('"ADS · Estácio",', VERDE)],
              [("  trabalho: ", CIANO), ('"QA · SEFAZ/RS",', VERDE)],
              [("  foco: ", CIANO), ('["qa", "requisitos"],', VERDE)],
              [("  bagagem: ", CIANO), ('"10+ anos em processos",', VERDE)],
              [("}", SUAVE)]]
    for i, partes in enumerate(linhas):
        y = jy + 50 + i * 21
        s += t(jx + 18, y, i + 1, 10, "#4a5168", MONO)
        spans = "".join(f"<tspan fill='{c}'>{escape(x)}</tspan>" for x, c in partes)
        s += f"<text x='{jx + 38}' y='{y}' font-size='11.5' {MONO} xml:space='preserve'>{spans}</text>"
    s += cursor(jx + 49, jy + 165, ROXO, 14)
    svg("header", W, 300, s)


def botoes():
    for nome, rotulo, w, fill, cor in [("b-linkedin", "LINKEDIN", 110, FUNDO, TXT), ("b-cv", "▤  BAIXAR CURRÍCULO", 210, ROXO, "#14101f"),
                                       ("b-email", "E-MAIL", 100, FUNDO, TXT)]:
        svg(nome, w, 36, r(1, 1, w - 2, 34, fill, 4) + t(w / 2, 23, rotulo, 12, cor, SANS, "text-anchor='middle' font-weight='700' letter-spacing='2' xml:space='preserve'"))


def sobre():
    s = card(1, 1, W - 2, 300, ROXO, tinta=False)
    s += f"<defs>{grad('varre', [(0, ROXO, 0), (.5, ROXO, .09), (1, ROXO, 0)], True)}</defs>"
    s += r(2, -60, W - 4, 60, "url(#varre)")[:-2] + ">" + anima("y", "-60;301", 5) + "</rect>"
    for d in ("M14 34V14H34", f"M{W-34} 14H{W-14}V34", "M14 268V288H34", f"M{W-34} 288H{W-14}V268"):
        s += f"<path d='{d}' fill='none' stroke='#4a4370' stroke-width='1.5'/>"
    for i, linha in enumerate(["Analista de QA e homologação em um sistema de gestão de contratos do setor público.",
                               "Trago mais de 10 anos de rotinas administrativas: entendo o processo antes",
                               "de testar a tela, e escrevo o que o usuário precisa de um jeito que o dev entende."]):
        s += t(42, 50 + i * 27, linha, 15.5)
    s += r(42, 122, 56, 3, ROXO, 1.5) + r(42, 140, W - 84, 1, BORDA)
    itens = [("AGORA", CIANO, "QA, homologação e requisitos no projeto SIGECOFI (SEFAZ/RS)"),
             ("ESTUDO", ROXO, "CTFL (ISTQB) e Análise e Desenvolvimento de Sistemas"),
             ("CONSTRUINDO", VERDE, "Máquina Caseira de Edição, Livro-caixa offline e Robô de Ofertas"),
             ("APRENDENDO", ROSA, "Automação com Python e Playwright, SQL e React"),
             ("DISPONÍVEL", LARANJA, "Remoto, ou híbrido na Grande Porto Alegre e Vale dos Sinos")]
    for i, (rot, cor, txt) in enumerate(itens):
        y = 168 + i * 26
        s += f"<path d='M46 {y-9}l5 5-5 5-5-5z' fill='{cor}'/>" + t(62, y, rot, 11.5, cor, MONO, "font-weight='700' letter-spacing='2'") + t(210, y, txt, 13.5)
    svg("sobre", W, 302, s)


def conquistas():
    dados = [(OURO, "10+", "ANOS", "Processos e rotinas", "Setor público · desde 2012", "Experiência administrativa", "antes de chegar ao QA"),
             ("#cbd5e1", "70+", "AZURE DEVOPS", "Bugs e melhorias", "2026 · homologação", "Registrados com evidências", "e acompanhados até corrigir"),
             (CIANO, "</>", "PROTÓTIPO", "Telas navegáveis", "HTML · CSS · JavaScript", "Regra de negócio validada", "antes de ir para o dev")]
    s = ""
    for i, (cor, sel, rot, nome, meta, l1, l2) in enumerate(dados):
        x = 1 + i * 290
        s += card(x, 1, 278, 150, cor, i * .6, False, True)
        s += f"<circle cx='{x+42}' cy='50' r='25' fill='{cor}' fill-opacity='.14' stroke='{cor}' stroke-opacity='.7'/>"
        s += t(x + 42, 56, sel, 16, cor, SANS, "text-anchor='middle' font-weight='800'")
        s += t(x + 80, 42, rot, 10, cor, MONO, "font-weight='700' letter-spacing='2'") + t(x + 80, 62, nome, 15, extra="font-weight='700'")
        s += t(x + 18, 100, meta, 11, SUAVE, MONO) + t(x + 18, 122, l1, 12) + t(x + 18, 139, l2, 12)
    svg("conquistas", W, 154, s)


def projeto(slug, cor, tags, nome, status, scor, desc, tecs, atraso):
    s = card(1, 1, 423, 196, cor, atraso)
    s += t(20, 32, tags, 10.5, cor, MONO, "font-weight='700' letter-spacing='2'")
    lw = len(status) * 6.6 + 30
    s += r(405 - lw, 18, lw, 20, scor, 10, f"fill-opacity='.12' stroke='{scor}' stroke-opacity='.55'")
    s += f"<circle cx='{417 - lw}' cy='28' r='3' fill='{scor}'>" + anima("opacity", "1;.3;1", 2) + "</circle>"
    s += t(425 - lw, 32, status, 10, scor, MONO, f"font-weight='700' textLength='{len(status)*6.6:.0f}'")
    s += t(20, 62, nome, 21, extra="font-weight='800'")
    for i, linha in enumerate(textwrap.wrap(desc, 60)[:3]):
        s += t(20, 90 + i * 19, linha, 12.5, "#aab2c5")
    x = 20
    for item in tecs.split(","):
        larg = len(item) * 6.6 + 20
        s += r(x, 158, larg, 22, cor, 11, f"fill-opacity='.13' stroke='{cor}' stroke-opacity='.45'") + t(x + 10, 173, item, 11, cor, MONO, f"textLength='{len(item)*6.6:.0f}'")
        x += larg + 8
    svg(f"p-{slug}", 425, 198, s)


DESTAQUE = [
    ("prototipos", CIANO, "WEB · REQUISITOS", "Protótipos navegáveis", "PRIVADO", SUAVE, "Telas que funcionam de verdade para validar regra de negócio com gestores antes do desenvolvimento.", "HTML,CSS,JavaScript"),
    ("ofertas", LARANJA, "AUTOMAÇÃO · AFILIADOS", "Robô de Ofertas", "EM USO", VERDE, "Busca promoções em marketplaces e publica em grupo de WhatsApp com link de afiliado.", "Python,Node.js,APIs"),
    ("jogos", ROXO, "WEB · CATÁLOGO", "Biblioteca de Jogos", "PRIVADO", SUAVE, "Catálogo com mais de 180 jogos, com filtros e detalhes, salvo no próprio navegador.", "HTML,CSS,localStorage"),
    ("salgrosso", ROSA, "SITE · NEGÓCIO LOCAL", "Sal Grosso", "PRIVADO", SUAVE, "Site e base de conhecimento para um projeto de churrasco em Esteio/RS.", "HTML,CSS,JavaScript"),
]
CONSTRUCAO = [
    ("maquina", VERDE, "PYTHON · VÍDEO · IA", "Máquina Caseira", "EM CONSTRUÇÃO", LARANJA, "Editor de vídeo local: transcreve, corta silêncios e legenda, sem pagar assinatura.", "Python,Whisper,FFmpeg"),
    ("caixa", CIANO, "WEB · FINANÇAS", "Livro-caixa offline", "EM CONSTRUÇÃO", LARANJA, "Controle e projeção financeira no navegador, com os dados criptografados.", "HTML,JavaScript,AES-256"),
]
STACK = [("QA E REQUISITOS", ["Testes manuais", "Regressão", "UAT", "User Stories", "Gherkin", "Azure DevOps", "Scrum", "ITIL"]),
         ("WEB E AUTOMAÇÃO", ["HTML", "CSS", "JavaScript", "Python*", "Playwright*", "React*", "TypeScript*"]),
         ("DADOS E IA", ["SQL Server*", "Power BI*", "Excel", "Claude Code", "Gemini"]),
         ("FERRAMENTAS", ["Git", "GitHub", "GitHub Actions", "VS Code", "DBeaver*"])]


def stack():
    s, y = card(1, 1, W - 2, 236, ROXO, tinta=False), 34
    for nome, itens in STACK:
        s += f"<path d='M26 {y-9}l5 5-5 5-5-5z' fill='{ROXO}'/>" + t(40, y, nome, 11.5, TXT, MONO, "font-weight='700' letter-spacing='1'")
        x = 210
        for item in itens:
            estudo = item.endswith("*")
            nm = item.rstrip("*")
            larg = len(nm) * 6.4 + 16
            cor = LARANJA if estudo else "#3b4256"
            s += r(x, y - 15, larg, 21, "#171b27", 4, f"stroke='{cor}'") + t(x + 8, y, nm, 11, TXT, MONO, f"textLength='{len(nm)*6.4:.0f}'")
            x += larg + 6
        y += 46
    s += r(26, 213, 10, 10, "none", 2, f"stroke='{LARANJA}'") + t(42, 222, "contorno laranja = ainda em estudo", 11, SUAVE, MONO)
    svg("stack", W, 238, s)


def baixar(url):
    cab = {"User-Agent": "perfil-generator"}
    if os.getenv("GH_TOKEN") and "api.github.com" in url:
        cab["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=cab), timeout=30) as resp:
        return resp.read().decode()


def contribuicoes():
    html = baixar(f"https://github.com/users/{USER}/contributions")
    dias = {m.group(2): m.group(1) for m in re.finditer(r'data-date="([\d-]+)"[^>]*?id="([^"]+)"', html)}
    qtd = {}
    for alvo, texto in re.findall(r'<tool-tip[^>]*?for="([^"]+)"[^>]*>\s*([^<]+)<', html):
        n = re.match(r"(\d+)", texto.strip())
        if alvo in dias:
            qtd[dias[alvo]] = int(n.group(1)) if n else 0
    if not qtd:
        raise SystemExit("GitHub mudou a página de contribuições; SVGs antigos mantidos.")
    return sorted(qtd.items())


def estatisticas(dados):
    ini = date.fromisoformat(dados[0][0])
    desloc = (ini.weekday() + 1) % 7
    maior = max(n for _, n in dados) or 1
    celulas, meses, ultimo = [], [], None
    for d, n in dados:
        dia = date.fromisoformat(d)
        pos = (dia - ini).days + desloc
        celulas.append((pos // 7, pos % 7, n))
        if pos % 7 == 0 and dia.month != ultimo:
            if ultimo is not None:
                meses.append((pos // 7, MESES[dia.month - 1]))
            ultimo = dia.month
    total = sum(n for _, n in dados)
    ativos = sum(1 for _, n in dados if n)
    seq = melhor = 0
    for _, n in dados:
        seq = seq + 1 if n else 0
        melhor = max(melhor, seq)
    repos = [x for x in json.loads(baixar(f"https://api.github.com/users/{USER}/repos?per_page=100")) if not x["fork"]]
    ling = {}
    for x in repos:
        for k, v in json.loads(baixar(x["languages_url"])).items():
            ling[k] = ling.get(k, 0) + v

    s = ""
    for i, (n, rot, sub, cor) in enumerate([(total, "CONTRIBUIÇÕES", "no último ano", ROXO), (ativos, "DIAS ATIVOS", "no último ano", CIANO),
                                             (melhor, "SEQUÊNCIA", "maior, em dias", VERDE), (len(repos), "REPOSITÓRIOS", "públicos", ROSA)]):
        x = 1 + i * 217
        s += card(x, 1, 207, 126, cor, i * .5, False) + r(x + 18, 20, 22, 3, cor, 1.5)
        s += t(x + 18, 68, n, 32, extra="font-weight='800'") + t(x + 18, 92, rot, 11, cor, MONO, "font-weight='700' letter-spacing='1'") + t(x + 18, 110, sub, 11, SUAVE, MONO)
    svg("stats", W, 128, s)

    s = card(1, 1, W - 2, 112, ROXO, tinta=False) + t(20, 30, "LINGUAGENS MAIS USADAS", 11.5, ROXO, MONO, "font-weight='700' letter-spacing='1'")
    s += t(W - 20, 30, "repositórios públicos", 10.5, SUAVE, MONO, "text-anchor='end'")
    soma, x = sum(ling.values()) or 1, 20.0
    for i, (nome, v) in enumerate(sorted(ling.items(), key=lambda p: -p[1])[:6]):
        cor = (OURO, ROSA, ROXO, CIANO, VERDE, LARANJA)[i]
        larg = v / soma * (W - 40)
        s += r(f"{x:.1f}", 46, f"{larg:.1f}", 9, cor)
        lx, ly = 20 + (i % 3) * 270, 80 + (i // 3) * 22
        s += f"<circle cx='{lx+4}' cy='{ly-4}' r='4' fill='{cor}'/>" + t(lx + 16, ly, nome, 12.5, extra="font-weight='600'") + t(lx + 180, ly, f"{v/soma:.1%}", 11, SUAVE, MONO, "text-anchor='end'")
        x += larg
    svg("linguagens", W, 114, s)

    nivel = lambda n: "#1a1d2a" if not n else "#3b2a72" if n <= maior * .25 else "#5b3fb0" if n <= maior * .5 else "#8b5cf6" if n <= maior * .75 else "#c4b5fd"
    cab = lambda titulo: (t(20, 30, titulo, 11.5, ROXO, MONO, "font-weight='700' letter-spacing='1'")
                          + t(W - 20, 30, f"{total} contribuições", 12, TXT, MONO, "text-anchor='end'"))
    s = card(1, 1, W - 2, 190, ROXO, tinta=False) + cab("CONTRIBUIÇÕES NO ÚLTIMO ANO")
    for col, nome in meses:
        s += t(58 + col * 14.6, 52, nome, 10, SUAVE, MONO)
    for lin, nome in ((1, "seg"), (3, "qua"), (5, "sex")):
        s += t(24, 69 + lin * 14.6, nome, 10, SUAVE, MONO)
    for col, lin, n in celulas:
        s += r(f"{58 + col*14.6:.1f}", f"{60 + lin*14.6:.1f}", 11.5, 11.5, nivel(n), 2.5)
    s += t(W - 150, 180, "menos", 10, SUAVE, MONO)
    for i, q in enumerate((0, .2, .4, .7, 1)):
        s += r(W - 108 + i * 14, 171, 10, 10, nivel(q * maior), 2)
    s += t(W - 36, 180, "mais", 10, SUAVE, MONO)
    svg("contrib2d", W, 192, s)

    s = card(1, 1, W - 2, 358, ROXO, tinta=False) + cab("CONTRIBUIÇÕES NO ÚLTIMO ANO · 3D")
    for i, (v, rot, cor) in enumerate([(ativos, "dias ativos", CIANO), (f"{melhor} dias", "maior sequência", VERDE), (f"{total/(ativos or 1):.1f}", "média por dia ativo", ROXO)]):
        x = 20 + i * 130
        s += r(x, 46, 16, 3, cor, 1.5) + t(x, 70, v, 18, extra="font-weight='800'") + t(x, 86, rot, 10, SUAVE, MONO)
    P = lambda *pts, f: f"<polygon points='{' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)}' fill='{f}'/>"
    for col, lin, n in sorted(celulas):
        x, y = 100 + col * 13 - lin * 9, 150 + col * 2.7 + lin * 7
        h = 4 + (n / maior) ** .55 * 66 if n else 1.5
        a, b, c, d = (x, y - h), (x + 11, y + 2.3 - h), (x + 3, y + 8 - h), (x - 8, y + 5.7 - h)
        base = lambda p: (p[0], p[1] + h)
        cor = nivel(n)
        s += P(d, c, base(c), base(d), f=cor) + P(b, c, base(c), base(b), f="#0b0d15") + P(b, c, base(c), base(b), f=cor).replace("/>", " fill-opacity='.55'/>") + P(a, b, c, d, f=cor)
        s += P(a, b, c, d, f="#ffffff").replace("/>", " fill-opacity='.14'/>") if n else ""
    for col, nome in meses:
        s += t(100 + col * 13 - 62, 150 + col * 2.7 + 62, nome, 10, SUAVE, MONO)
    svg("contrib3d", W, 360, s)


def readme():
    def img(n, alt, w="100%", link=None):
        tag = f'<img src="assets/{n}.svg" width="{w}" alt="{alt}">'
        return f'<a href="{link}">{tag}</a>' if link else tag

    def grade(lista):
        itens = "\n".join(img(f"p-{p[0]}", p[3], "49%") for p in lista)
        return f'<p align="center">\n{itens}\n</p>'

    botoes_html = " ".join([img("b-linkedin", "LinkedIn", "110", LINKEDIN), img("b-cv", "Baixar currículo", "210", "assets/curriculo.pdf"),
                            img("b-email", "E-mail", "100", f"mailto:{EMAIL}")])
    icones = "html,css,js,ts,react,nodejs,python,git,github,githubactions,azure,vscode"
    blocos = [
        img("header", "Guilherme Braga - QA, Requisitos e Sustentação"), f'<p align="center">{botoes_html}</p>',
        img("t-sobre", "whoami"), img("sobre", "QA e homologação, com 10+ anos de rotinas administrativas. Estudando CTFL."),
        img("t-conquistas", "conquistas"), img("conquistas", "10+ anos em processos; 70+ bugs e melhorias; protótipos navegáveis"),
        img("t-projetos", "projetos em destaque"), grade(DESTAQUE),
        img("t-construcao", "em construção"), grade(CONSTRUCAO),
        '<p align="center"><sub>🔒 Projetos pessoais, ainda em repositórios privados. Construídos com apoio de IA; requisitos e validação meus.</sub></p>',
        img("t-stack", "stack"), f'<p align="center"><img src="https://skillicons.dev/icons?i={icones}&perline=12" alt="tecnologias"></p>',
        img("stack", "; ".join(n + ": " + ", ".join(i.rstrip("*") for i in it) for n, it in STACK)),
        img("t-stats", "atividade"), img("stats", "estatísticas"), img("linguagens", "linguagens"), img("contrib2d", "contribuições"), img("contrib3d", "contribuições em 3D"),
        img("t-contato", "contato"),
        f'<p align="center"><i>Aberto a oportunidades em QA, Requisitos e Sustentação de Sistemas.</i><br>\n'
        f'<a href="{LINKEDIN}">LinkedIn</a> · <a href="assets/curriculo.pdf">Currículo (PDF)</a> · <a href="https://github.com/{USER}?tab=repositories">Repositórios</a></p>',
    ]
    texto = "\n\n".join(blocos) + "\n"
    (RAIZ / "README.md").write_text(texto, "utf-8")
    lateral = ("<aside><img class='foto' src='avatar.jpg'><h1>Guilherme Alves Braga</h1><h2>gui-braga-91</h2>"
               f"<p class='bio'>{escape(BIO)}</p><div class='editar'>Edit profile</div>"
               "<p>🏢 SEFAZ/RS</p><p>📍 Novo Hamburgo, RS</p><p>🔗 in/guilherme-alves-braga</p></aside>")
    estilo = ("<style>body{background:#0d1117;color:#8b949e;font:14px 'Segoe UI',sans-serif;margin:0;padding:24px;display:flex;gap:24px;width:1216px}"
              "aside{width:296px;flex:none}.foto{width:296px;height:296px;border-radius:50%;border:1px solid #30363d}"
              "h1{color:#e6edf3;font-size:24px;margin:16px 0 0}h2{font-weight:300;font-size:20px;margin:0}.bio{color:#e6edf3;font-size:16px;line-height:1.5}"
              ".editar{border:1px solid #30363d;background:#21262d;color:#c9d1d9;text-align:center;padding:6px;border-radius:6px;font-weight:600}"
              "main{border:1px solid #30363d;border-radius:6px;padding:16px;width:860px}main small{display:block;margin-bottom:12px;color:#e6edf3}"
              "main img{vertical-align:top;margin:3px 0}main p{margin:6px 0}a{color:#58a6ff}</style>")
    (RAIZ / "preview.html").write_text(f"<!doctype html><meta charset='utf-8'>{estilo}<body>{lateral}<main><small>{USER} / README.md</small>"
                                       + texto.replace("\n\n", "<div style='height:10px'></div>") + "</main>", "utf-8")


if __name__ == "__main__":
    SAIDA.mkdir(exist_ok=True)
    for velho in SAIDA.glob("*.svg"):
        velho.unlink()
    dados = contribuicoes()
    header(); botoes(); sobre(); conquistas(); stack()
    for i, p in enumerate(DESTAQUE + CONSTRUCAO):
        projeto(*p, i * .45)
    for num, (nome, cmd, rot) in enumerate([("sobre", "whoami", "SOBRE"), ("conquistas", "cat conquistas.log", "CONQUISTAS"),
                                            ("projetos", "ls projetos/ --destaque", "PROJETOS"), ("construcao", "git checkout em-construcao", "EM CONSTRUÇÃO"),
                                            ("stack", "cat stack.json", "TECNOLOGIAS"), ("stats", "git log --stat --all", "ATIVIDADE"),
                                            ("contato", "./contato.sh", "CONTATO")], 1):
        secao(nome, f"{num:02d}", cmd, rot)
    estatisticas(dados); readme()
    print("OK:", len(list(SAIDA.glob("*.svg"))), "SVGs")
