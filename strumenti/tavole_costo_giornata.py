# Genera le tavole del documento n. 4 "Quanto costa una giornata del tuo studio" e la domanda lime sul costo della giornata (15-16/12/2026)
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
<span style="padding: 16px 22px; font-weight: 700; letter-spacing: 0.12em; text-transform: uppercase">Il conto · documento n. 4</span>
<span style="padding: 16px 22px; border-left: 2px solid #121214">15/12/2026</span>
<span style="padding: 16px 22px; border-left: 2px solid #121214; font-weight: 700">{i} / 5</span>
</div>
{centro}
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 40px; font-size: 24px; color: #55545C; border-top: 2px solid #121214; padding-top: 18px"><span style="max-width: 760px">{piede}</span>{LOGO}</div>
</div>'''

def etichetta(t): return f'<span style="font-size: 28px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase; color: {OLIVA}">{t}</span>'
def big(t, px, extra=''): return f'<span style="font-family: \'{BG}\', sans-serif; font-weight: 800; font-size: {px}px; line-height: 0.95; letter-spacing: -0.04em;{extra}">{t}</span>'

T = {}
# Formato nuovo (10/12): la tabella da tenere già nella prima tavola.
# Ipotesi come lo strumento del sito: RAL x 1,38 + 6.000 € di spese a persona, diviso 210 giornate.
def costo(ral): return (ral * 1.38 + 6000) / 210
cel = 'display: grid; grid-template-columns: 1.3fr 1fr 1fr; align-items: baseline'
righe = ''
for i, ral in enumerate([20000, 25000, 30000, 35000, 40000]):
    g = costo(ral); gs = f'{round(g):,}'.replace(',', '.'); ms = f'{round(g / 2):,}'.replace(',', '.')
    rs = f'{ral:,}'.replace(',', '.')
    righe += (f'<div style="{cel}; border-bottom: 2px solid #121214{"; border-top: 2px solid #121214" if i == 0 else ""}">'
              f'<span style="padding: 16px 0; font-size: 42px; font-weight: 700">{rs} €</span>'
              f'<span style="padding: 16px 0; text-align: right; font-family: \'{BG}\', sans-serif; font-weight: 800; font-size: 62px; letter-spacing: -0.03em; color: {OLIVA}">{gs} €</span>'
              f'<span style="padding: 16px 0; text-align: right; font-size: 40px; font-weight: 700; color: #2E2D33">{ms} €</span></div>')
T['costo-giornata-1'] = doc(1, f'''<div style="display: flex; flex-direction: column; gap: 30px">
{etichetta('Da tenere · prima dei preventivi 2027')}
{big(f'Quanto ti costa una <span style="color: {OLIVA}">giornata</span>?', 104, ' line-height: 0.92; letter-spacing: -0.045em')}
<div style="display: flex; flex-direction: column">
<div style="{cel}; padding-bottom: 12px; font-size: 25px; font-weight: 700; color: #2E2D33"><span>stipendio lordo (RAL)</span><span style="text-align: right">una giornata</span><span style="text-align: right">mezza giornata</span></div>
{righe}
</div>
</div>''', 'Esempio. Ipotesi: RAL × 1,38, 6.000 € di spese a persona, 210 giornate l’anno.')

T['costo-giornata-2'] = doc(2, f'''<div style="display: flex; flex-direction: column; gap: 34px">
{etichetta('Come si conta')}
<div style="display: flex; flex-direction: column">
<div style="display: flex; justify-content: space-between; align-items: baseline; padding: 20px 0; border-top: 2px solid #121214; border-bottom: 2px solid #121214"><span style="font-size: 36px; font-weight: 700">Stipendio lordo</span>{big('30.000 €', 64)}</div>
<div style="display: flex; justify-content: space-between; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214"><span style="font-size: 36px; font-weight: 700">× 1,38 · quanto costa allo studio</span>{big('41.400 €', 64)}</div>
<div style="display: flex; justify-content: space-between; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214"><span style="font-size: 36px; font-weight: 700">+ la sua parte delle spese</span>{big('6.000 €', 64)}</div>
<div style="display: flex; justify-content: space-between; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214"><span style="font-size: 36px; font-weight: 700">÷ giornate in un anno</span>{big('210', 64)}</div>
</div>
<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="font-size: 40px; font-weight: 700">Una giornata costa</span>{big('226 €', 150, f' color: {OLIVA}')}</div>
</div>''', 'Contributi, TFR e INAIL: 1,38 è una stima, il dato esatto lo dà il consulente.')

def pr(nome, g, m, top=False):
    return (f'<div style="display: grid; grid-template-columns: 1.6fr 1fr 1fr; align-items: baseline; border-bottom: 2px solid #121214{"; border-top: 2px solid #121214" if top else ""}">'
            f'<span style="padding: 20px 0; font-size: 40px; font-weight: 700">{nome}</span>'
            f'<span style="padding: 20px 0; text-align: right; font-family: \'{BG}\', sans-serif; font-weight: 800; font-size: 62px; letter-spacing: -0.03em">{g}</span>'
            f'<span style="padding: 20px 0; text-align: right; font-size: 38px; font-weight: 700; color: #2E2D33">{m}</span></div>')
T['costo-giornata-3'] = doc(3, f'''<div style="display: flex; flex-direction: column; gap: 30px">
<div style="display: flex; justify-content: space-between; align-items: center">{etichetta('Non solo i dipendenti')}<span style="padding: 8px 18px; border: 2px solid #121214; border-radius: 24px; font-size: 22px; font-weight: 700">Esempio</span></div>
<div style="display: flex; flex-direction: column">
<div style="display: grid; grid-template-columns: 1.6fr 1fr 1fr; padding-bottom: 12px; font-size: 25px; font-weight: 700; color: #2E2D33"><span>chi lavora sulle commesse</span><span style="text-align: right">giornata</span><span style="text-align: right">mezza</span></div>
{pr('Titolare', '219 €', '110 €', top=True)}{pr('Dipendente', '226 €', '113 €')}{pr('Collaboratrice a partita IVA', '143 €', '71 €')}
</div>
<div style="display: flex; justify-content: space-between; align-items: baseline; padding-top: 10px"><span style="font-size: 40px; font-weight: 700">Media dello studio</span>{big('196 €', 140, f' color: {OLIVA}')}</div>
<span style="font-size: 32px; line-height: 1.4; color: #2E2D33">Anche il titolare costa: quello che vuole guadagnare in un anno, diviso le sue giornate.</span>
</div>''', 'Dati di esempio dello strumento gratuito su clepsi.it.')

T['costo-giornata-4'] = doc(4, f'''<div style="display: flex; flex-direction: column; gap: 48px">
{etichetta('A cosa serve')}
<div style="display: flex; flex-direction: column; gap: 14px; border-top: 2px solid #121214; padding-top: 26px">
<span style="font-size: 32px; font-weight: 700; color: #2E2D33">Una parcella da 10.000 €, con una giornata da 196 €</span>
{big(f'copre <span style="color: {OLIVA}">51</span> giornate.', 116, ' line-height: 0.92')}
</div>
<div style="display: flex; flex-direction: column; gap: 14px; border-top: 2px solid #121214; padding-top: 26px">
<span style="font-size: 54px; line-height: 1.25">Se ne servono di più, la commessa <b>ti costa</b>. Anche quando il fatturato cresce.</span>
</div>
</div>''', 'Esempio. 10.000 € ÷ 196 € = 51 giornate.')

T['costo-giornata-5'] = doc(5, f'''<div style="display: flex; flex-direction: column; gap: 40px">
{etichetta('Per il tuo studio')}
<div style="display: flex; flex-direction: column"><div style="display: flex; gap: 28px; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214; border-top: 2px solid #121214">{big('1', 64, f' color: {OLIVA}')}{big('Una riga per persona, anche tu.', 54)}</div><div style="display: flex; gap: 28px; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214">{big('2', 64, f' color: {OLIVA}')}{big('Le spese dell’anno, divise su tutti.', 54)}</div><div style="display: flex; gap: 28px; align-items: baseline; padding: 20px 0; border-bottom: 2px solid #121214">{big('3', 64, f' color: {OLIVA}')}{big('Il numero da battere in ogni commessa.', 54)}</div></div>
{big('Salva la tabella.', 120, ' line-height: 0.94; letter-spacing: -0.045em')}
<span style="font-size: 32px; line-height: 1.4; color: #2E2D33">I preventivi 2027 partono da qui. Il conto persona per persona lo fai gratis su clepsi.it.</span>
</div>''', 'Clepsi conta le giornate di ogni commessa, con due tap la sera.')

pill = 'display: flex; align-items: center; gap: 22px; min-height: 84px; padding: 0 30px; border-radius: 42px; background: #0B0B0D; color: #F6F5F1; font-size: 34px; font-weight: 600'
T['domanda-costo-giornata'] = f'''<div style="width: 1080px; height: 1350px; box-sizing: border-box; padding: 96px 88px 80px; font-family: 'DM Sans', sans-serif; display: flex; flex-direction: column; justify-content: space-between; background: #D4FF3A; color: #0B0B0D">
<div style="display: flex; flex-direction: column; gap: 6px">
<span style="font-size: 30px; font-weight: 700; letter-spacing: 0.14em; text-transform: uppercase">Il tuo numero</span>
<span style="font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 200px; line-height: 0.85; letter-spacing: -0.05em">€ / giorno</span>
</div>
<div style="display: flex; flex-direction: column; gap: 36px">
<span style="font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 84px; line-height: 0.98; letter-spacing: -0.035em">Quanto ti costa una giornata di lavoro?</span>
<div style="display: flex; flex-direction: column; gap: 14px">
<span style="{pill}"><span style="color: #D4FF3A; font-weight: 800">A</span>Lo so all’euro</span><span style="{pill}"><span style="color: #D4FF3A; font-weight: 800">B</span>Lo so a spanne</span><span style="{pill}"><span style="color: #D4FF3A; font-weight: 800">C</span>Non l’ho mai calcolato</span>
</div></div>
<div style="display: flex; align-items: flex-end; justify-content: space-between; gap: 40px; font-size: 28px">
<span>Rispondi nei commenti con A, B o C.</span>
<span style="display: flex; align-items: center; gap: 12px; font-family: 'Bricolage Grotesque', sans-serif; font-weight: 800; font-size: 36px"><svg width="40" height="40" viewBox="0 0 22 22" aria-hidden="true"><circle cx="11" cy="11" r="9.5" fill="none" stroke="#0B0B0D" stroke-width="1.6"></circle><path d="M11 1.5 A9.5 9.5 0 0 0 11 20.5 Z" fill="#0B0B0D"></path></svg>Clepsi</span>
</div></div>'''

for n, body in T.items():
    (G / f'{n}.dc.html').write_text(HEAD.format(n=n) + body + TAIL)
    print(n)
