# Genera le tavole del documento n. 3 "Il conto di fine anno" e la domanda lime "Fine 2026"
# in grafiche/*.dc.html (stesso stile del documento n. 2). Poi: render_ig.py grafiche <uscita> fine-anno-1,...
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
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400..800&amp;family=DM+Sans:opsz,wght@9..40,400..700&amp;display=swap" rel="stylesheet">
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
LOGO = ('<span style="display: flex; align-items: center; gap: 10px; font-family: \'Bricolage Grotesque\', sans-serif; font-weight: 800; font-size: 30px; color: #121214">'
        '<svg width="36" height="36" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="9.5" fill="none" stroke="#121214" stroke-width="1.6"></circle>'
        '<path d="M11 1.5 A9.5 9.5 0 0 0 11 20.5 Z" fill="#121214"></path></svg>Clepsi</span>')
OLIVA = '#4A5A00'

def doc(i, centro, piede):
    return f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 80px 88px 72px; font-family: 'DM Sans', sans-serif; display: flex; flex-direction: column; justify-content: space-between; background: #F6F5F1; color: #121214">
<div style="display: grid; grid-template-columns: 1fr auto auto; border: 2px solid #121214; font-size: 24px">
<span style="padding: 16px 22px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase">Il conto · documento n. 3</span>
<span style="padding: 16px 22px; border-left: 2px solid #121214">8/12/2026</span>
<span style="padding: 16px 22px; border-left: 2px solid #121214; font-weight: 700">{i} / 5</span>
</div>
{centro}
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 40px; font-size: 24px; color: #55545C; border-top: 2px solid #121214; padding-top: 18px"><span style="max-width: 760px">{piede}</span>{LOGO}</div>
</div>'''

def etichetta(t): return f'<span style="font-size: 28px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: {OLIVA}">{t}</span>'
def big(t, px, extra=''): return f'<span style="font-family: \'{BG}\', sans-serif; font-weight: 800; font-size: {px}px; line-height: 0.95; letter-spacing: -0.04em;{extra}">{t}</span>'

T = {}
T['fine-anno-1'] = doc(1, f'''<div style="display: flex; flex-direction: column; gap: 40px">
{etichetta('Oggetto')}
{big('Il conto di fine anno.', 72)}
{big(f'Quanto ti ha reso ogni <span style="color: {OLIVA}">giornata</span> del 2026?', 128, ' line-height: 0.9; letter-spacing: -0.05em')}
</div>''', 'Per studi di architettura e ingegneria. La tabella è nella prossima tavola.')

celle = 'display: grid; grid-template-columns: 2.2fr 1.4fr 1fr 1.3fr 1.3fr 1.4fr; align-items: center'
def riga(vals, top=False, esempio=False):
    st = f'{celle}; min-height: 132px; border-bottom: 2px solid #121214' + ('; border-top: 2px solid #121214' if top else '')
    out = []
    for j, v in enumerate(vals):
        al = 'left' if j == 0 else 'right'
        if esempio:
            col = '#9A3B2E' if j == 5 else '#121214'
            fs = 30 if j == 0 else 34
            fam = f"font-family: '{BG}', sans-serif; font-weight: 800; letter-spacing: -0.02em" if j else 'font-weight: 700'
            out.append(f'<span style="text-align: {al}; white-space: nowrap; font-size: {fs}px; {fam}; color: {col}">{v}</span>')
        else:
            out.append(f'<span style="text-align: {al}; font-size: 30px; color: #B5B3AA">{v}</span>')
    return f'<div style="{st}">' + ''.join(out) + '</div>'
intest = ''.join(f'<span style="text-align: {"left" if j==0 else "right"}">{h}</span>' for j, h in enumerate(['commessa','compenso','giornate','resa a giornata','costo giornata','esito']))
vuote = ''.join(riga(['']*6) for _ in range(4))
T['fine-anno-2'] = doc(2, f'''<div style="display: flex; flex-direction: column; gap: 26px">
<div style="display: flex; justify-content: space-between; align-items: center">{etichetta('Da tenere · le commesse chiuse nel 2026')}</div>
<div style="display: flex; flex-direction: column">
<div style="{celle}; padding-bottom: 14px; font-size: 22px; font-weight: 700; color: #2E2D33">{intest}</div>
{riga(['Esempio', '10.000 €', '35', '286 €', '320 €', '−1.200 €'], top=True, esempio=True)}
{vuote}
</div>
<span style="font-size: 30px; line-height: 1.4; color: #2E2D33">Resa = compenso ÷ giornate. Esito = (resa − costo) × giornate.</span>
</div>''', 'Riga di esempio: 10.000 € ÷ 35 giornate = 286 €, contro 320 € di costo.')

T['fine-anno-3'] = doc(3, f'''<div style="display: flex; flex-direction: column; gap: 52px">
{etichetta('Come si conta')}
<div style="display: flex; flex-direction: column; gap: 10px; border-top: 2px solid #121214; padding-top: 24px">
<span style="font-size: 30px; font-weight: 700; color: #2E2D33">La resa di una commessa</span>
{big(f'compenso ÷ giornate', 100)}
<span style="font-size: 32px; line-height: 1.35; color: #2E2D33">Le mezze giornate contano metà.</span>
</div>
<div style="display: flex; flex-direction: column; gap: 10px; border-top: 2px solid #121214; padding-top: 24px">
<span style="font-size: 30px; font-weight: 700; color: #2E2D33">Poi la confronti con il costo di una giornata dello studio</span>
<span style="font-size: 54px; line-height: 1.3">Sopra: <b style="color: {OLIVA}">in attivo</b>. Sotto: <b>in perdita</b>.</span>
</div>
<span style="font-size: 32px; line-height: 1.4; color: #2E2D33">Il costo della tua giornata lo calcoli gratis su clepsi.it.</span>
</div>''', 'Il fatturato dice quanto hai incassato. La resa dice quanto ti ha reso il lavoro.')

def rr(g, e, top=False, warn=False):
    col = OLIVA if not warn else '#121214'
    return (f'<div style="display: grid; grid-template-columns: 1fr 1fr 1fr; align-items: baseline; border-bottom: 2px solid #121214{"; border-top: 2px solid #121214" if top else ""}">'
            f'<span style="padding: 18px 0; font-size: 44px; font-weight: 700">{g}</span>'
            f'<span style="padding: 18px 0; text-align: right; font-family: \'{BG}\', sans-serif; font-weight: 800; font-size: 60px; letter-spacing: -0.03em; color: {col}">{e}</span>'
            f'<span style="padding: 18px 0; text-align: right; font-size: 30px; font-weight: 700; color: {"#4A5A00" if not warn else "#9A3B2E"}">{"in attivo" if not warn else "in perdita"}</span></div>')
T['fine-anno-4'] = doc(4, f'''<div style="display: flex; flex-direction: column; gap: 26px">
<div style="display: flex; justify-content: space-between; align-items: center">{etichetta('Una parcella da 10.000 €')}<span style="padding: 8px 18px; border: 2px solid #121214; border-radius: 24px; font-size: 22px; font-weight: 700">Esempio</span></div>
<div style="display: flex; flex-direction: column">
<div style="display: grid; grid-template-columns: 1fr 1fr 1fr; padding-bottom: 14px; font-size: 25px; font-weight: 700; color: #2E2D33"><span>giornate</span><span style="text-align: right">resa a giornata</span><span style="text-align: right">a 320 €/giorno</span></div>
{rr(25, '400 €', top=True)}{rr(30, '333 €')}{rr(35, '286 €', warn=True)}{rr(40, '250 €', warn=True)}{rr(45, '222 €', warn=True)}
</div>
<span style="font-size: 36px; line-height: 1.35">Con una giornata da 320 €, la stessa parcella va in perdita <b>oltre le 31 giornate</b>.</span>
</div>''', 'Dati di esempio. 10.000 € ÷ 320 € = 31,25 giornate.')

T['fine-anno-5'] = doc(5, f'''<div style="display: flex; flex-direction: column; gap: 36px">
{etichetta('Le giornate non le hai segnate?')}
<div style="display: flex; flex-direction: column"><div style="display: flex; gap: 28px; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214; border-top: 2px solid #121214">{big('1', 64, f' color: {OLIVA}')}{big('Riapri l’agenda dei mesi di lavoro.', 54)}</div><div style="display: flex; gap: 28px; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214">{big('2', 64, f' color: {OLIVA}')}{big('Contale in mezze giornate.', 54)}</div><div style="display: flex; gap: 28px; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214">{big('3', 64, f' color: {OLIVA}')}{big('Parti dall’ultima commessa chiusa.', 54)}</div></div>
{big('Salva la tabella.', 120, ' line-height: 0.94; letter-spacing: -0.045em')}
<span style="font-size: 32px; line-height: 1.4; color: #2E2D33">I preventivi di gennaio si fanno su questi numeri.</span>
</div>''', 'Clepsi conta le giornate di ogni commessa, con due tap la sera.')

T['domanda-fine-anno'] = f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 96px 88px 80px; font-family: 'DM Sans', sans-serif; display: flex; flex-direction: column; justify-content: space-between; background: #D4FF3A; color: #0B0B0D">
<div style="display: flex; flex-direction: column; gap: 6px">
<span style="font-size: 30px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase">Il conto del</span>
<span style="font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 240px; line-height: 0.85; letter-spacing: -0.05em">2026</span>
</div>
<div style="display: flex; flex-direction: column; gap: 36px">
<span style="font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 84px; line-height: 0.98; letter-spacing: -0.035em">Le «piccole modifiche» le hai fatte pagare?</span>
<div style="display: flex; flex-direction: column; gap: 14px">
<span style="display: flex; align-items: center; gap: 22px; min-height: 84px; padding: 0 30px; border-radius: 42px; background: #0B0B0D; color: #F6F5F1; font-size: 34px; font-weight: 600"><span style="color: #D4FF3A; font-weight: 800">A</span>Le ho quotate prima di farle</span><span style="display: flex; align-items: center; gap: 22px; min-height: 84px; padding: 0 30px; border-radius: 42px; background: #0B0B0D; color: #F6F5F1; font-size: 34px; font-weight: 600"><span style="color: #D4FF3A; font-weight: 800">B</span>Ne ho parlato a fine lavori</span><span style="display: flex; align-items: center; gap: 22px; min-height: 84px; padding: 0 30px; border-radius: 42px; background: #0B0B0D; color: #F6F5F1; font-size: 34px; font-weight: 600"><span style="color: #D4FF3A; font-weight: 800">C</span>Le ho fatte e basta</span>
</div></div>
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 40px; font-size: 28px">
<span>Rispondi nei commenti con A, B o C.</span>
<span style="display: flex; align-items: center; gap: 12px; font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 36px"><svg width="40" height="40" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="9.5" fill="none" stroke="#0B0B0D" stroke-width="1.6"></circle><path d="M11 1.5 A9.5 9.5 0 0 0 11 20.5 Z" fill="#0B0B0D"></path></svg>Clepsi</span>
</div></div>'''

for n, body in T.items():
    (G / f'{n}.dc.html').write_text(HEAD.format(n=n) + body + TAIL)
    print(n)
