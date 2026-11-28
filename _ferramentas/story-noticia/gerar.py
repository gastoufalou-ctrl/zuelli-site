"""Gera o story "<viu essa?>" da Zuelli (1080x1920) a partir de um JSON.

Uso:
  python3 gerar.py noticia.json saida.png

Campos do JSON:
  titulo   notícia reescrita com as palavras da Zuelli (até ~110 caracteres)
  fonte    nome do veículo ou da empresa que anunciou (ex.: "Blog do Google Brasil")
  data     data da notícia (ex.: "20/10/2026")
  muda     "o que muda para você", 1 ou 2 frases práticas (até ~170 caracteres)
  fechamento opcional: frase final (padrão: "Quer entender o que isso muda no seu caso? Me chama no direct.")
  fundo    opcional: "escuro" (padrão), "turquesa" ou "claro", para variar o feed de stories

Requisitos: python3 com playwright e um Chrome/Chromium (executável em CHROME ou /usr/bin/google-chrome).
"""
import json, os, sys, asyncio, html

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTES = os.path.join(AQUI, "fontes")

TEMAS = {
    "escuro":   dict(bg="#10181A", txt="#F3F6F5", sub="#BFCDCA", ac="#2DD4BF", card="#1A2528", borda="#2A3639", traco="#F3F6F5", z="#2DD4BF"),
    "turquesa": dict(bg="#2DD4BF", txt="#10181A", sub="#10181A", ac="#0B4F4B", card="rgba(16,24,26,.08)", borda="rgba(16,24,26,.25)", traco="#10181A", z="#F3F6F5"),
    "claro":    dict(bg="#F3F6F5", txt="#10181A", sub="#34413F", ac="#0B7A75", card="#FFFFFF", borda="#D9E0DE", traco="#10181A", z="#0B7A75"),
}

def logo(t):
    return (f'<svg viewBox="6 20 108 56" width="84" height="44" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M28 30 L12 48 L28 66 M92 30 L108 48 L92 66" stroke="{t["traco"]}" stroke-opacity=".35" stroke-width="7"/>'
            f'<path d="M42 28 H78 M42 68 H78" stroke="{t["traco"]}" stroke-width="8"/>'
            f'<path d="M78 28 L42 68" stroke="{t["z"]}" stroke-width="8"/></g></svg>')

def montar(d):
    t = TEMAS.get(d.get("fundo", "escuro"), TEMAS["escuro"])
    d = {"fechamento": "Quer entender o que isso muda no seu caso? Me chama no direct.", **d}
    e = {k: html.escape(str(v)) for k, v in d.items()}
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>
@font-face{{font-family:SG;src:url(file://{FONTES}/SpaceGrotesk-300-700.woff2) format('woff2');font-weight:300 700}}
@font-face{{font-family:SM;src:url(file://{FONTES}/SpaceMono-400.woff2) format('woff2')}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;background:{t["bg"]};color:{t["txt"]};font-family:SG,sans-serif;-webkit-font-smoothing:antialiased}}
.s{{width:1080px;height:1920px;padding:250px 96px 300px;display:flex;flex-direction:column}}
.tag{{font-family:SM;font-size:36px;color:{t["ac"]}}}
.tit{{font-size:84px;font-weight:600;letter-spacing:-.035em;line-height:1.05;margin-top:34px}}
.fonte{{font-family:SM;font-size:26px;color:{t["sub"]};opacity:.8;margin-top:28px}}
.card{{margin-top:56px;border-radius:32px;background:{t["card"]};border:2px solid {t["borda"]};padding:40px 44px}}
.rot{{font-family:SM;font-size:26px;color:{t["ac"]}}}
.muda{{font-size:44px;line-height:1.3;font-weight:500;margin-top:14px;color:{t["txt"]}}}
.perg{{font-size:46px;font-weight:600;letter-spacing:-.02em;line-height:1.25;margin-top:64px}}
.pe{{display:flex;align-items:center;gap:16px;font-size:34px;font-weight:600}}
</style></head><body><div class="s">
<div class="tag">&lt;viu essa?&gt;</div>
<div class="tit">{e["titulo"]}</div>
<div class="fonte">fonte: {e["fonte"]} · {e["data"]}</div>
<div class="card"><div class="rot">o que muda para você</div><div class="muda">{e["muda"]}</div></div>
<div class="perg">{e["fechamento"]}</div>
<div style="flex:1"></div>
<div class="pe">{logo(t)}<span>@zuellidev</span></div>
</div></body></html>'''

async def render(d, saida):
    from playwright.async_api import async_playwright
    f = os.path.join(AQUI, "_tmp.html")
    open(f, "w", encoding="utf-8").write(montar(d))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"),
                                    args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.goto("file://" + f)
        await pg.evaluate("document.fonts.ready")
        await pg.wait_for_timeout(200)
        await pg.screenshot(path=saida)
        await b.close()
    os.remove(f)

if __name__ == "__main__":
    dados = json.load(open(sys.argv[1], encoding="utf-8"))
    asyncio.run(render(dados, sys.argv[2]))
    print("ok", sys.argv[2])
