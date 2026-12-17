# Genera il carosello «Dizionario dello studio» (22/12/2026, 7 tavole) e il post «Frasi da cliente #1» (23/12/2026)
# in grafiche/*.dc.html. Poi: render_ig.py grafiche <uscita> dizionario-1,...,dizionario-7,frasi-cliente-1
import pathlib
G = pathlib.Path(__file__).resolve().parent.parent / 'grafiche'
HEAD = '''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<title>{n}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&amp;family=DM+Sans:ital,opsz,wght@0,9..40,400..700;1,9..40,400..700&amp;display=swap" rel="stylesheet">
<style>body{{margin:0}}</style>
</helmet>
'''
TAIL = '''
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1080,"height":1350}}'>
class Component extends DCLogic {
  renderVals() { return {}; }
}
</script>
</body>
</html>
'''
BG = "Bricolage Grotesque"
def logo(col):
    return (f'<span style="display: flex; align-items: center; gap: 10px; font-family: \'{BG}\', sans-serif; font-weight: 800; font-size: 30px; color: {col}">'
            f'<svg width="36" height="36" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="9.5" fill="none" stroke="{col}" stroke-width="1.6"></circle>'
            f'<path d="M11 1.5 A9.5 9.5 0 0 0 11 20.5 Z" fill="{col}"></path></svg>Clepsi</span>')

def pagina(i, centro):
    return f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 80px 88px 72px; font-family: 'DM Sans', sans-serif; display: flex; flex-direction: column; justify-content: space-between; background: #F6F5F1; color: #121214">
<div style="display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #121214; padding-bottom: 18px; font-size: 24px">
<span style="font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase">Dizionario dello studio</span>
<span style="font-weight: 700">{i} / 7</span>
</div>
{centro}
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 40px; font-size: 24px; color: #55545C; border-top: 2px solid #121214; padding-top: 18px"><span>Edizione aggiornata · durate indicative</span>{logo('#121214')}</div>
</div>'''

def voce(parola, cat, definizione, durata):
    return f'''<div style="display: flex; flex-direction: column; gap: 40px">
<span style="font-family: '{BG}', sans-serif; font-weight: 800; font-size: 104px; line-height: 0.95; letter-spacing: -0.04em">{parola}</span>
<span style="font-size: 40px; font-style: italic; color: #55545C">{cat}</span>
<span style="align-self: flex-start; padding: 18px 30px; background: #121214; color: #D4FF3A; font-family: '{BG}', sans-serif; font-weight: 800; font-size: 76px; letter-spacing: -0.03em; border-radius: 16px">{durata}</span>
<span style="font-size: 46px; line-height: 1.3; max-width: 860px">{definizione}</span>
</div>'''

T = {}
T['dizionario-1'] = pagina(1, f'''<div style="display: flex; flex-direction: column; gap: 36px">
<span style="font-family: '{BG}', sans-serif; font-weight: 800; font-size: 150px; line-height: 0.9; letter-spacing: -0.05em">Dizionario<br>dello studio.</span>
<span style="align-self: flex-start; padding: 14px 26px; background: #D4FF3A; font-size: 40px; font-weight: 700; border-radius: 14px">Edizione aggiornata.</span>
<span style="font-size: 40px; line-height: 1.35; color: #2E2D33; max-width: 820px">Cinque parole che senti ogni settimana, tradotte in giornate.</span>
</div>''')
T['dizionario-2'] = pagina(2, voce('Un’idea veloce', 'locuzione', 'Di solito arriva il venerdì pomeriggio.', 'tre giornate'))
T['dizionario-3'] = pagina(3, voce('Cinque minuti in cantiere', 'locuzione', 'Più il traffico. All’andata e al ritorno.', 'mezza giornata'))
T['dizionario-4'] = pagina(4, voce('Tanto è solo una variante', 'locuzione', 'Mai fatturate. Vedi anche: «già che ci siamo».', 'due giornate'))
T['dizionario-5'] = pagina(5, voce('Preventivo di massima', 'sostantivo maschile', 'Una giornata di lavoro che non compare in nessun preventivo.', 'una giornata'))
T['dizionario-6'] = pagina(6, f'''<div style="display: flex; flex-direction: column; gap: 40px">
<span style="font-family: '{BG}', sans-serif; font-weight: 800; font-size: 104px; line-height: 0.95; letter-spacing: -0.04em">Te lo pago alla fine</span>
<span style="font-size: 40px; font-style: italic; color: #55545C">locuzione</span>
<span style="font-size: 64px; line-height: 1.2">Vedi alla voce <span style="background: #D4FF3A; padding: 0 12px">«fine»</span>.</span>
</div>''')
T['dizionario-7'] = pagina(7, f'''<div style="display: flex; flex-direction: column; gap: 40px">
<span style="font-family: '{BG}', sans-serif; font-weight: 800; font-size: 128px; line-height: 0.92; letter-spacing: -0.045em">Manca una voce?</span>
<span style="font-size: 52px; line-height: 1.3">Scrivila nei commenti: le migliori entrano nella prossima edizione.</span>
<span style="align-self: flex-start; padding: 18px 30px; background: #121214; color: #D4FF3A; font-family: '{BG}', sans-serif; font-weight: 800; font-size: 52px; border-radius: 16px">Ogni sera / due tap.</span>
</div>''')

T['frasi-cliente-1'] = f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 96px 88px 80px; font-family: 'DM Sans', sans-serif; display: flex; flex-direction: column; justify-content: space-between; background: #121214; color: #F6F5F1">
<span style="font-size: 28px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: #C9C8C2">Frasi da cliente · n. 1</span>
<div style="display: flex; flex-direction: column; gap: 56px">
<span style="font-family: '{BG}', sans-serif; font-weight: 800; font-size: 132px; line-height: 0.95; letter-spacing: -0.045em">«È solo una piccola modifica.»</span>
<span style="font-size: 48px; line-height: 1.35; color: #D4FF3A; font-weight: 600">Mezza giornata.<br>Poi un’altra.<br>Poi un’altra.</span>
</div>
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 40px; font-size: 26px; color: #C9C8C2"><span>Mandaci la frase del tuo cliente.</span>{logo('#F6F5F1')}</div>
</div>'''

for n, body in T.items():
    (G / f'{n}.dc.html').write_text(HEAD.format(n=n) + body + TAIL)
    print(n)
