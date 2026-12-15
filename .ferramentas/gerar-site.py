import re, sys, pathlib, html

SRC = pathlib.Path("/mnt/project-files/playstore/textos")
OUT = pathlib.Path(sys.argv[1])
EMAIL = "contato@boboti.com.br"

LANGS = {
    "pt": dict(src="politica-de-privacidade.md", path="capy-nhac/privacidade", html="pt-BR",
               label="Português", date="Última atualização: 14 de dezembro de 2026", home="Boboti"),
    "en": dict(src="politica-de-privacidade-en.md", path="capy-nhac/privacy", html="en",
               label="English", date="Last updated: December 14, 2026", home="Boboti"),
    "es": dict(src="politica-de-privacidade-es.md", path="capy-nhac/privacidad", html="es",
               label="Español", date="Última actualización: 14 de diciembre de 2026", home="Boboti"),
}

CSS = """
@font-face{font-family:Baloo;src:url(/baloo2.ttf) format("truetype");font-display:swap}
*{box-sizing:border-box}
body{margin:0;background:#FFF4DC;color:#3B2414;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
header{background:#4FB3BF;color:#fff;padding:18px 20px}
header .in,main,footer .in{max-width:760px;margin:0 auto}
header a{color:#fff;text-decoration:none;display:flex;align-items:center;gap:12px;font:700 26px Baloo,system-ui,sans-serif}
header img{width:44px;height:44px;border-radius:12px}
main{padding:24px 20px 40px}
h1,h2{font-family:Baloo,system-ui,sans-serif;line-height:1.2}
h1{font-size:32px;margin:.4em 0 .2em}
h2{font-size:22px;margin:1.6em 0 .3em;color:#B9753F}
a{color:#0b6e7a}
.langs{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 8px}
.langs a,.langs span{padding:4px 12px;border-radius:999px;border:2px solid #4FB3BF;text-decoration:none;font-size:15px}
.langs span{background:#4FB3BF;color:#fff}
.date{color:#7a5a40;font-size:15px}
.card{background:#fff;border-radius:20px;padding:20px;display:flex;gap:18px;align-items:center;box-shadow:0 2px 0 #e8d9b8;margin:20px 0}
.card img{width:96px;height:96px;border-radius:22px;flex:none}
.card h2{margin:0 0 4px;color:#3B2414}
.card p{margin:0 0 8px}
footer{border-top:2px solid #e8d9b8;padding:18px 20px;font-size:15px;color:#7a5a40}
"""

def page(lang, title, body, desc):
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="/favicon.png">
<link rel="stylesheet" href="/estilo.css">
</head>
<body>
<header><div class="in"><a href="/"><img src="/icone-192.png" alt="">Boboti</a></div></header>
<main>
{body}
</main>
<footer><div class="in">Boboti · Brasil · <a href="mailto:{EMAIL}">{EMAIL}</a></div></footer>
</body>
</html>
"""

def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = s.replace(html.escape(EMAIL), f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    return s

def md(text, cfg):
    text = text.replace("[SEU E-MAIL DE CONTATO]", EMAIL)
    out, inlist = [], False
    for line in text.splitlines():
        line = line.rstrip()
        if line.startswith(("Última atualização", "Last updated", "Última actualización")):
            out.append(f'<p class="date">{html.escape(cfg["date"])}</p>'); continue
        if line.startswith("- "):
            if not inlist: out.append("<ul>"); inlist = True
            out.append(f"<li>{inline(line[2:])}</li>"); continue
        if inlist: out.append("</ul>"); inlist = False
        if not line: continue
        if line.startswith("## "): out.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("# "): out.append(f"<h1>{inline(line[2:])}</h1>")
        else: out.append(f"<p>{inline(line)}</p>")
    if inlist: out.append("</ul>")
    return "\n".join(out)

def langbar(cur):
    items = []
    for k, c in LANGS.items():
        if k == cur: items.append(f"<span>{c['label']}</span>")
        else: items.append(f'<a href="/{c["path"]}/" hreflang="{c["html"]}">{c["label"]}</a>')
    return '<nav class="langs">' + "".join(items) + "</nav>"

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "estilo.css").write_text(CSS.strip() + "\n")
for k, c in LANGS.items():
    src = (SRC / c["src"]).read_text()
    title = src.splitlines()[0].lstrip("# ").strip()
    body = langbar(k) + "\n" + md(src, c)
    d = OUT / c["path"]; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page(c["html"], title + " · Boboti", body, title))

home = f"""<h1>Boboti</h1>
<p>Jogos e apps feitos com carinho no Brasil.<br><span lang="en">Games and apps made with care in Brazil.</span></p>
<div class="card">
<img src="/icone.png" alt="Capy Nhac">
<div>
<h2>Capy Nhac</h2>
<p>Jogo infantil: dê a comida certa para a capivara e seus amigos.</p>
<p><strong>Política de privacidade:</strong>
<a href="/capy-nhac/privacidade/">Português</a> ·
<a href="/capy-nhac/privacy/" hreflang="en">English</a> ·
<a href="/capy-nhac/privacidad/" hreflang="es">Español</a></p>
</div>
</div>
<p>Contato / Contact: <a href="mailto:{EMAIL}">{EMAIL}</a></p>"""
(OUT / "index.html").write_text(page("pt-BR", "Boboti", home, "Boboti: jogos e apps feitos no Brasil."))

nf = """<h1>Página não encontrada</h1><p>Page not found · Página no encontrada</p><p><a href="/">Voltar para o início</a></p>"""
(OUT / "404.html").write_text(page("pt-BR", "404 · Boboti", nf, "Página não encontrada"))
(OUT / "CNAME").write_text("boboti.com.br\n")
(OUT / ".nojekyll").write_text("")
