# Tavole Instagram (1080x1350) della rubrica "Letture di studio".
# Uso: python3 strumenti/tavole_letture.py letture-di-studio/01-manzoni
# Legge <cartella>/tavole.json e scrive <cartella>/01-....jpg, 02-....jpg, ...
# Tipi di tavola: copertina, testo, numeri, elenco, domanda (vedi letture-di-studio/MODELLO.md).
# Nei testi si può usare HTML semplice: <b>, <i>, <s>, <span class="o"> (oliva), <br>.
import json, sys, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONTS = ROOT / 'strumenti' / 'fonts'
DIR = (ROOT / sys.argv[1]).resolve()
SPEC = json.loads((DIR / 'tavole.json').read_text(encoding='utf-8'))
N = len(SPEC['tavole'])
OLIVA, INK, CREMA, GRIGIO, LIME = '#4A5A00', '#121214', '#F6F5F1', '#55545C', '#D4FF3A'

CSS = f'''
@font-face {{ font-family: 'Bricolage Grotesque'; src: url('file://{FONTS}/bricolage-grotesque-latin-opsz.woff2') format('woff2'); font-weight: 200 800; }}
@font-face {{ font-family: 'DM Sans'; src: url('file://{FONTS}/DMSans-variable.ttf') format('truetype'); font-weight: 100 1000; }}
body {{ margin: 0; }}
.o {{ color: {OLIVA}; }}
.b {{ font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; letter-spacing: -0.04em; }}
s {{ text-decoration-color: #C8321E; text-decoration-thickness: 10px; }}
'''

def logo(col=INK, px=30):
    return (f'<span style="display:flex;align-items:center;gap:10px;font-family:\'Bricolage Grotesque\',sans-serif;font-weight:800;font-size:{px}px;color:{col}">'
            f'<svg width="{px+6}" height="{px+6}" viewBox="0 0 22 22"><circle cx="11" cy="11" r="9.5" fill="none" stroke="{col}" stroke-width="1.6"></circle>'
            f'<path d="M11 1.5 A9.5 9.5 0 0 0 11 20.5 Z" fill="{col}"></path></svg>Clepsi</span>')

def etichetta(t):
    return f'<span style="font-size:28px;font-weight:700;letter-spacing:0.14em;text-transform:uppercase;color:{OLIVA}">{t}</span>'

def foglio(i, centro, piede):
    testata = (f'<div style="display:grid;grid-template-columns:1fr auto auto;border:2px solid {INK};font-size:24px">'
               f'<span style="padding:16px 22px;font-weight:700;letter-spacing:0.12em;text-transform:uppercase">Letture di studio · n. {SPEC["numero"]}</span>'
               f'<span style="padding:16px 22px;border-left:2px solid {INK}">{SPEC["data"]}</span>'
               f'<span style="padding:16px 22px;border-left:2px solid {INK};font-weight:700">{i} / {N}</span></div>')
    return (f'<div style="width:1080px;height:1350px;box-sizing:border-box;padding:80px 88px 72px;font-family:\'DM Sans\',sans-serif;'
            f'display:flex;flex-direction:column;justify-content:space-between;background:{CREMA};color:{INK}">{testata}{centro}'
            f'<div style="display:flex;align-items:flex-end;justify-content:space-between;gap:40px;font-size:24px;color:{GRIGIO};'
            f'border-top:2px solid {INK};padding-top:18px"><span style="max-width:760px;line-height:1.35">{piede}</span>{logo()}</div></div>')

def copertina(t):
    return f'''<div style="display:flex;flex-direction:column;gap:40px">
{etichetta(t.get('etichetta', 'Una lettura per lo studio'))}
<span class="b" style="font-size:{t.get('px', 132)}px;line-height:0.92">{t['titolo']}</span>
<span style="font-size:46px;line-height:1.2;color:#2E2D33">{t.get('sottotitolo', '')}</span>
</div>'''

def testo(t):
    corpo = ''.join(f'<span style="font-size:36px;line-height:1.4;color:#2E2D33">{p}</span>' for p in t.get('paragrafi', []))
    return f'''<div style="display:flex;flex-direction:column;gap:38px">
{etichetta(t['etichetta'])}
<span class="b" style="font-size:{t.get('px', 96)}px;line-height:0.95">{t['grande']}</span>
{corpo}
</div>'''

def numeri(t):
    righe = ''.join(
        f'<div style="display:flex;flex-direction:column;gap:6px;padding:22px 0;border-bottom:2px solid {INK}">'
        f'<span class="b" style="font-size:{r.get("px", 92)}px;line-height:1;color:{r.get("colore", INK)}">{r["valore"]}</span>'
        f'<span style="font-size:32px;line-height:1.3;color:#2E2D33">{r["testo"]}</span></div>' for r in t['righe'])
    return f'''<div style="display:flex;flex-direction:column;gap:20px">
{etichetta(t['etichetta'])}
<div style="display:flex;flex-direction:column;border-top:2px solid {INK}">{righe}</div>
{f'<span style="font-size:32px;line-height:1.4;color:#2E2D33">{t["nota"]}</span>' if t.get('nota') else ''}
</div>'''

def elenco(t):
    ev = set(t.get('evidenza', []))
    voci = ''.join(
        f'<div style="display:flex;gap:24px;align-items:baseline;padding:12px 0;border-bottom:2px solid {INK}">'
        f'<span class="b" style="font-size:40px;color:{OLIVA if k + 1 in ev else "#B5B3AA"}">{k + 1}</span>'
        f'<span style="font-size:38px;font-weight:{700 if k + 1 in ev else 400};color:{INK if k + 1 in ev else "#6E6D73"}">{v}</span></div>'
        for k, v in enumerate(t['voci']))
    return f'''<div style="display:flex;flex-direction:column;gap:26px">
{etichetta(t['etichetta'])}
<span class="b" style="font-size:{t.get('px', 64)}px;line-height:0.98">{t['titolo']}</span>
<div style="display:flex;flex-direction:column;border-top:2px solid {INK}">{voci}</div>
{f'<span style="font-size:30px;line-height:1.4;color:#2E2D33">{t["nota"]}</span>' if t.get('nota') else ''}
</div>'''

def domanda(t, i):
    return f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:96px 88px 80px;font-family:'DM Sans',sans-serif;display:flex;flex-direction:column;justify-content:space-between;background:{LIME};color:#0B0B0D">
<div style="display:flex;justify-content:space-between;font-size:26px;font-weight:700;letter-spacing:0.12em;text-transform:uppercase"><span>Letture di studio · n. {SPEC["numero"]}</span><span>{i} / {N}</span></div>
<div style="display:flex;flex-direction:column;gap:40px">
<span style="font-size:34px;font-weight:700;letter-spacing:0.1em;text-transform:uppercase">{t.get('sopra', 'E nel tuo studio?')}</span>
<span class="b" style="font-size:{t.get('px', 100)}px;line-height:0.96">{t['domanda']}</span>
<span style="font-size:36px;line-height:1.35">{t.get('sotto', '')}</span>
</div>
<div style="display:flex;align-items:flex-end;justify-content:space-between;gap:40px;font-size:30px;font-weight:600">
<span>{t.get('piede', 'L’articolo completo: link in bio.')}</span>{logo('#0B0B0D', 36)}</div></div>'''

def pagina(i, t):
    tipo = t['tipo']
    if tipo == 'domanda':
        return domanda(t, i)
    centro = {'copertina': copertina, 'testo': testo, 'numeri': numeri, 'elenco': elenco}[tipo](t)
    return foglio(i, centro, t.get('piede', ''))

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
    for i, t in enumerate(SPEC['tavole'], 1):
        html = f'<!doctype html><html lang="it"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{pagina(i, t)}</body></html>'
        tmp = DIR / '_tavola.html'
        tmp.write_text(html, encoding='utf-8')
        pg.goto(tmp.as_uri())
        pg.evaluate('document.fonts.ready')
        ok = pg.evaluate("document.fonts.check('800 40px \"Bricolage Grotesque\"') && document.fonts.check('400 20px \"DM Sans\"')")
        nome = DIR / f'{i:02d}-{t.get("nome", t["tipo"])}.jpg'
        pg.screenshot(path=str(nome), type='jpeg', quality=92, clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1350})
        print(nome.name, 'font ok' if ok else 'FONT MANCANTE')
    tmp.unlink()
    b.close()
