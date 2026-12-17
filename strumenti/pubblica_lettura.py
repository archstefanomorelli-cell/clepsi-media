"""Prepara i file per pubblicare una Letture di studio.

Uso: python3 strumenti/pubblica_lettura.py letture-di-studio/NN-cognome
Crea nella cartella:
- copertina-linkedin.jpg  (1920x1080, dalla tavola di copertina di tavole.json)
- articolo-linkedin.html  (corpo dell'articolo per l'editor di LinkedIn, senza il titolo H1)
"""
import asyncio, html, json, pathlib, re, sys
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / 'strumenti' / 'fonts'
DIR = (ROOT / sys.argv[1]).resolve()
SPEC = json.loads((DIR / 'tavole.json').read_text())
cop = next(t for t in SPEC['tavole'] if t['tipo'] == 'copertina')
titolo = cop['titolo'].replace('<br>', ' ').replace('class="o"', 'style="color:#4A5A00"')

HTML = f"""<html><head><style>
@font-face{{font-family:'Bricolage Grotesque';src:url('file://{F}/bricolage-grotesque-latin-opsz.woff2') format('woff2');font-weight:200 800}}
@font-face{{font-family:'DM Sans';src:url('file://{F}/DMSans-variable.ttf');font-weight:100 1000}}
body{{margin:0}}</style></head><body>
<div style="width:1920px;height:1080px;box-sizing:border-box;padding:110px 140px;background:#F6F5F1;color:#121214;font-family:'DM Sans';display:flex;flex-direction:column;justify-content:space-between">
<div style="font-size:30px;font-weight:700;letter-spacing:0.14em;text-transform:uppercase;color:#4A5A00">Letture di studio · n. {SPEC['numero']}</div>
<div><div id="t" style="font-family:'Bricolage Grotesque';font-weight:800;font-size:170px;line-height:0.95;letter-spacing:-0.045em;max-width:1640px">{titolo}</div>
<div style="font-size:60px;margin-top:36px;color:#2E2D33;letter-spacing:-0.02em">{cop.get('sottotitolo','')}</div></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;gap:60px;border-top:3px solid #121214;padding-top:30px;font-size:30px;color:#55545C">
<span>{cop.get('piede','')}</span>
<span style="display:flex;align-items:center;gap:14px;font-family:'Bricolage Grotesque';font-weight:800;font-size:44px;color:#121214"><svg width="44" height="44" viewBox="0 0 22 22"><circle cx="11" cy="11" r="9.5" fill="none" stroke="#121214" stroke-width="1.8"/><path d="M11 1.5 A9.5 9.5 0 0 0 11 20.5 Z" fill="#121214"/></svg>Clepsi</span>
</div></div></body></html>"""

async def copertina():
    tmp = ROOT / '.copertina_linkedin.html'
    tmp.write_text(HTML)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1920, 'height': 1080})
        await pg.goto(tmp.as_uri())
        await pg.evaluate("Promise.all([document.fonts.load('800 100px \"Bricolage Grotesque\"'),document.fonts.load('400 30px \"DM Sans\"')])")
        # titolo troppo lungo: riduce finché sta in due righe
        for px in range(170, 90, -10):
            h = await pg.evaluate(f"(()=>{{const t=document.getElementById('t');t.style.fontSize='{px}px';return t.getBoundingClientRect().height}})()")
            if h <= px * 0.95 * 2 + 4:
                break
        await pg.screenshot(path=str(DIR / 'copertina-linkedin.jpg'), type='jpeg', quality=90)
        await b.close()
    tmp.unlink()

def articolo_html():
    out, inlist = [], False
    def inline(t):
        t = html.escape(t, quote=False)
        t = re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)
        return re.sub(r'(https?://\S+)', r'<a href="\1">\1</a>', t)
    for l in (DIR / 'articolo.md').read_text().split('\n'):
        if l.startswith('# ') or l.startswith('Bozza con note'):
            continue
        if l.startswith('- '):
            if not inlist: out.append('<ul>'); inlist = True
            out.append('<li>' + inline(l[2:]) + '</li>'); continue
        if inlist: out.append('</ul>'); inlist = False
        if not l.strip() or l.strip() == '---': continue
        if l.startswith('## '): out.append('<h2>' + inline(l[3:]) + '</h2>')
        elif l.strip() == 'Fonti': out.append('<h3>Fonti</h3>')
        else: out.append('<p>' + inline(l) + '</p>')
    if inlist: out.append('</ul>')
    (DIR / 'articolo-linkedin.html').write_text(''.join(out))

asyncio.run(copertina())
articolo_html()
print('ok:', DIR / 'copertina-linkedin.jpg', DIR / 'articolo-linkedin.html')
