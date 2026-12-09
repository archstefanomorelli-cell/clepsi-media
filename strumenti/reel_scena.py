"""Reel di scena (PIANO.md, "Reel: video veri, non demo dell'app", 9/12): una clip Kling vera, gancio al fotogramma zero,
orari che salgono sulla scena, rivelazione, poi 2-3 s di app (i due tap) e la chiusura. Ultimo istante uguale al primo (loop).

Uso: python3 strumenti/reel_scena.py <reel>          esce in lavoro/scena/<reel>.mp4 e copertine/<reel>.jpg
Clip in sorgenti/scene/. Prompt delle scene: reel/scene-kling.md. Solo i suoni dell'app: la musica la aggiunge Stefano.
Su Instagram: etichetta "creato con IA".
"""
import subprocess, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from reel_lib import overlay
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
SC, APP, AUD, FONTS = ROOT / 'sorgenti' / 'scene', ROOT / 'sorgenti' / 'app', ROOT / 'sorgenti' / 'audio', ROOT / 'strumenti' / 'fonts'
W = ROOT / 'lavoro' / 'scena'; W.mkdir(parents=True, exist_ok=True)
FPS, GANCIO, LOOP = 30, 1.6, 0.4
LIME, NERO = '#D4FF3A', '#0B0B0D'
PX, PY, PW, PH = 280, 340, 520, 1064   # telefono nella zona sicura di Instagram

REEL = {
    # lunedì 14/12 · scena 1
    'scena-1-cantiere': {
        'clip': ('scena-cantiere.mp4', 0, 6.0), 'lento': 1.0,
        'gancio': '*«Passo un attimo»* in cantiere.',
        # orologio che corre (idea di Stefano, 9/12): da 18:30:00 a 20:15:00, sempre più veloce, con le etichette che cambiano
        'orologio': ((18, 30), (20, 15), [(18 * 60 + 30, '«passo un attimo»'), (19 * 60 + 2, '«due parole» con l’impresa'), (19 * 60 + 48, 'ancora qui')]),
        'rivela': ('Mezza giornata.', 'Su quale commessa?', 'Esempio con tempi tipici.'), 'rivela_d': 2.6,
        'app_sopra': 'Alle 19, una domanda', 'app_titolo': 'Mattina in studio, pomeriggio *in cantiere.*',
    },
}

DOMANDA = [('domanda_c-0', 0.2, 1.8), ('domanda_c-1', 0.6, 1.333), ('domanda_c-2', 0.2, 1.4), ('domanda_c-3', 0.0, 0.7), ('domanda_c-4', 0.0, 1.3)]
TOCCHI = [('clepsi_tocco_mattina', 0.8), ('clepsi_tocco_pomeriggio', 1.6 + 0.733 + 0.4), ('clepsi_giornata_registrata', 1.6 + 0.733 + 1.2 + 0.55)]

CSS = (f"@font-face{{font-family:'Bricolage Grotesque';src:url('file://{FONTS}/bricolage-grotesque-latin-opsz.woff2') format('woff2');font-weight:200 800}}"
       f"@font-face{{font-family:'DM Sans';src:url('file://{FONTS}/DMSans-variable.ttf') format('truetype');font-weight:100 1000}}"
       "html,body{margin:0;background:transparent}*{box-sizing:border-box}body{width:1080px;height:1920px;position:relative;"
       "font-family:'DM Sans',sans-serif;color:#F6F5F1}.b{font-family:'Bricolage Grotesque',sans-serif;font-weight:800}")

def render(items, outdir):
    outdir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        for name, body in items.items():
            tmp = outdir / '_t.html'
            tmp.write_text(f"<!doctype html><html lang='it'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>", encoding='utf-8')
            pg.goto(tmp.as_uri())
            pg.evaluate("Promise.all([document.fonts.load(\"800 40px 'Bricolage Grotesque'\"), document.fonts.load(\"400 20px 'DM Sans'\"), document.fonts.load(\"700 20px 'DM Sans'\")]).then(()=>document.fonts.ready)")
            if not pg.evaluate("document.fonts.check(\"800 40px 'Bricolage Grotesque'\")"): raise SystemExit('FONT MANCANTE')
            pg.screenshot(path=str(outdir / f'{name}.png'), omit_background=True)
        tmp.unlink(); b.close()

def orologio_mov(nome, cfg, durata):
    (h0, m0), (h1, m1), etichette = cfg
    a, b = (h0 * 60 + m0) * 60, (h1 * 60 + m1) * 60
    n = int(round(durata * FPS))
    cartella = W / f'{nome}-orologio'; cartella.mkdir(exist_ok=True)
    for f in cartella.glob('*.png'): f.unlink()
    cifra = lambda c, w: f"<span style='display:inline-block;width:{w};text-align:center'>{c}</span>"
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page(viewport={'width': 1080, 'height': 1920})
        tmp = cartella / '_t.html'
        tmp.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body><div id='o'></div></body></html>", encoding='utf-8')
        pg.goto(tmp.as_uri())
        pg.evaluate("Promise.all([document.fonts.load(\"800 40px 'Bricolage Grotesque'\"), document.fonts.load(\"700 20px 'DM Sans'\")])")
        for i in range(n):
            x = min(1.0, i / max(1, n - 1 - int(0.4 * FPS)))      # gli ultimi 0,4 s fermo su 20:15:00
            sec = int(a + (b - a) * x ** 1.7)                       # sempre più veloce
            hh, mm, ss = sec // 3600, sec // 60 % 60, sec % 60
            et = [t for m, t in etichette if sec // 60 >= m][-1]
            grande = ''.join(cifra(c, '0.6em' if c.isdigit() else '0.28em') for c in f'{hh:02d}:{mm:02d}')
            piccolo = ''.join(cifra(c, '0.6em' if c.isdigit() else '0.28em') for c in f':{ss:02d}')
            html = ("<div style='position:absolute;inset:auto 0 0 0;height:1100px;background:linear-gradient(rgba(11,11,13,0),rgba(11,11,13,.7) 50%,rgba(11,11,13,.82))'></div>"
                    f"<div class='b' style='position:absolute;left:66px;top:1040px;width:960px;white-space:nowrap;letter-spacing:-.02em;line-height:.85'>"
                    f"<span style='font-size:240px;color:{LIME}'>{grande}</span><span style='font-size:120px;color:#F6F5F1;opacity:.85'>{piccolo}</span></div>"
                    f"<div style='position:absolute;left:84px;top:1300px;width:900px;font-size:54px;font-weight:700;line-height:1.15'>{et}</div>")
            pg.evaluate('h => document.getElementById("o").innerHTML = h', html)
            pg.screenshot(path=str(cartella / f'{i:04d}.png'), omit_background=True)
        tmp.unlink(); br.close()
    mov = W / f'{nome}-orologio.mov'
    ff(['-framerate', str(FPS), '-i', str(cartella / '%04d.png'), '-c:v', 'qtrle', '-pix_fmt', 'argb', str(mov)])
    return mov

def tit(t):
    p = t.split('*')
    return ''.join(f"<span style='color:{LIME}'>{x}</span>" if i % 2 else x for i, x in enumerate(p))

LOGO = (f"<svg width='72' height='72' viewBox='0 0 22 22'><circle cx='11' cy='11' r='9.5' fill='none' stroke='{LIME}' stroke-width='1.5'/>"
        f"<path d='M11 1.5 A9.5 9.5 0 0 0 11 20.5 Z' fill='{LIME}'/></svg>")

def ff(args): subprocess.run(['ffmpeg', '-v', 'error', '-y'] + args, check=True)

def suoni_wav(nome, suoni, tot):
    aud = W / f'{nome}-audio.wav'
    args = []
    for s, _, _ in suoni: args += ['-i', str(AUD / f'{s}.wav')]
    fc = ';'.join(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={v},adelay={int(t * 1000)}|{int(t * 1000)}[s{i}]' for i, (_, t, v) in enumerate(suoni))
    fc += ';' + ''.join(f'[s{i}]' for i in range(len(suoni))) + f'amix=inputs={len(suoni)}:normalize=0,apad,atrim=0:{tot:.3f},loudnorm=I=-16:TP=-1.5[a]'
    ff(args + ['-filter_complex', fc, '-map', '[a]', '-ar', '48000', str(aud)])
    return aud

def reel(nome, r):
    f, a, b = r['clip']
    durata_scena = (b - a) * r['lento']
    t_scena_fine = GANCIO + durata_scena             # la scena parte sotto il gancio, dal fotogramma zero
    t_riv = t_scena_fine
    t_app = t_riv + r['rivela_d']
    d_app = sum(y - x for _, x, y in DOMANDA)
    t_fine = t_app + d_app
    tot = t_fine + 2.0
    passi = r.get('passi', [])
    passo = (t_scena_fine - GANCIO) / max(1, len(passi))
    # 1. scena: la clip parte al fotogramma zero, poi resta ferma sull'ultimo fotogramma sotto la rivelazione
    scena = W / f'{nome}-scena.mp4'
    ff(['-i', str(SC / f), '-vf', f"trim={a}:{b},setpts=(PTS-STARTPTS)*{r['lento']},scale=1080:1920:flags=lanczos,fps={FPS},"
        f"tpad=stop_mode=clone:stop_duration=30,trim=0:{t_app:.3f},format=yuv420p,setsar=1", '-an', '-c:v', 'libx264', '-crf', '16', str(scena)])
    # 2. telefono con i due tap
    pezzi = []
    for i, (p, x, y) in enumerate(DOMANDA):
        o = W / f'{nome}-d{i}.mp4'
        ff(['-i', str(APP / f'{p}.mp4'), '-vf', f'trim={x}:{y},setpts=PTS-STARTPTS,fps={FPS},format=yuv420p,setsar=1', '-an', '-c:v', 'libx264', '-crf', '16', str(o)])
        pezzi.append(o)
    lst = W / f'{nome}.txt'; lst.write_text(''.join(f"file '{p}'\n" for p in pezzi))
    tel = W / f'{nome}-tel.mp4'
    ff(['-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(tel)])
    # 3. base: scena, poi nero con il telefono
    base = W / f'{nome}-base.mp4'
    ff(['-i', str(scena), '-f', 'lavfi', '-i', f'color=c=0x0B0B0D:s=1080x1920:r={FPS}:d={tot - LOOP - t_app:.3f}', '-i', str(tel),
        '-filter_complex', f'[0:v]split[s0][s1];[s1]trim=0:{1 / FPS:.4f},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={LOOP},trim=0:{LOOP},setpts=PTS-STARTPTS[primo];'
        f'[2:v]scale={PW}:{PH}[t];[1:v][t]overlay={PX}:{PY}:eof_action=repeat[nero];[s0][nero][primo]concat=n=3:v=1:a=0,format=yuv420p,setsar=1[v]',
        '-map', '[v]', '-t', f'{tot:.3f}', '-c:v', 'libx264', '-crf', '16', str(base)])
    if 'orologio' in r:
        mov = orologio_mov(nome, r['orologio'], t_riv - GANCIO)
        con = W / f'{nome}-base-orologio.mp4'
        ff(['-i', str(base), '-itsoffset', f'{GANCIO:.3f}', '-i', str(mov), '-filter_complex',
            f"[1:v]format=rgba,fade=t=in:st={GANCIO:.3f}:d=0.25:alpha=1,fade=t=out:st={t_riv - 0.25:.3f}:d=0.25:alpha=1[o];"
            "[0:v][o]overlay=0:0:eof_action=pass,format=yuv420p[v]", '-map', '[v]', '-c:v', 'libx264', '-crf', '16', str(con)])
        base = con
    # 4. sovrimpressioni
    g = ("<div style='position:absolute;inset:0;background:rgba(11,11,13,.80)'></div>"
         f"<div class='b' style='position:absolute;left:80px;top:560px;width:920px;font-size:124px;line-height:.98;letter-spacing:-.045em'>{tit(r['gancio'])}</div>")
    alto = ("<div style='position:absolute;inset:0 0 auto 0;height:700px;background:linear-gradient(rgba(11,11,13,.8),rgba(11,11,13,0))'></div>"
            f"<div class='b' style='position:absolute;left:80px;top:200px;width:920px;font-size:80px;line-height:1;letter-spacing:-.04em;text-shadow:0 2px 24px rgba(0,0,0,.4)'>{tit(r['gancio'])}</div>")
    basso = "<div style='position:absolute;inset:auto 0 0 0;height:1100px;background:linear-gradient(rgba(11,11,13,0),rgba(11,11,13,.7) 50%,rgba(11,11,13,.82))'></div>"
    def p_html(ora, label):
        return (f"<div class='b' style='position:absolute;left:80px;top:1080px;width:920px;font-size:230px;line-height:.85;letter-spacing:-.05em;color:{LIME}'>{ora}</div>"
                f"<div style='position:absolute;left:84px;top:1300px;width:900px;font-size:54px;font-weight:700;line-height:1.15'>{label}</div>")
    u1, u2, nota = r['rivela']
    riv = ("<div style='position:absolute;inset:0;background:rgba(11,11,13,.86)'></div>"
           "<div style='position:absolute;left:80px;top:640px;width:920px;display:flex;flex-direction:column;gap:18px'>"
           f"<span class='b' style='font-size:124px;line-height:.96;letter-spacing:-.045em'>{u1}</span>"
           f"<span class='b' style='font-size:124px;line-height:.96;letter-spacing:-.045em;color:{LIME}'>{u2}</span>"
           f"<span style='font-size:36px;color:#A9A8B2;margin-top:40px'>{nota}</span></div>")
    cornice = ("<svg width='1080' height='1920' style='position:absolute;inset:0'><defs><mask id='m'><rect width='1080' height='1920' fill='white'/>"
               f"<rect x='{PX}' y='{PY}' width='{PW}' height='{PH}' rx='54' fill='black'/></mask></defs><rect width='1080' height='1920' fill='#0B0B0D' mask='url(#m)'/>"
               f"<rect x='{PX - 3}' y='{PY - 3}' width='{PW + 6}' height='{PH + 6}' rx='57' fill='none' stroke='#2E2E34' stroke-width='3'/></svg>"
               f"<div style='position:absolute;left:0;right:0;top:{PY + PH + 22}px;text-align:center;font-size:24px;color:#8E8D96'>Studio e dati di esempio</div>")
    did = (f"<div style='position:absolute;left:80px;top:170px;width:920px'><div style='font-size:30px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{LIME}'>{r['app_sopra']}</div>"
           f"<div class='b' style='font-size:62px;line-height:1.02;letter-spacing:-.035em;margin-top:14px'>{tit(r['app_titolo'])}</div></div>")
    fine = (f"<div style='position:absolute;inset:0;background:{NERO}'></div>"
            f"<div class='b' style='position:absolute;left:80px;top:620px;width:920px;font-size:150px;line-height:.95;letter-spacing:-.05em'>Ogni sera<br><span style='color:{LIME}'>due tap.</span></div>"
            "<div style='position:absolute;left:84px;top:1000px;width:900px;font-size:44px;line-height:1.3;color:#C9C8D0'>E sai quanto ti rende ogni commessa, mentre la fai.</div>"
            f"<div style='position:absolute;left:0;right:0;top:1360px;display:flex;justify-content:center;align-items:center;gap:20px'>{LOGO}"
            "<span class='b' style='font-size:64px;letter-spacing:-.04em'>Clepsi</span><span style='font-size:36px;color:#A9A8B2;margin-left:16px'>clepsi.it</span></div>")
    items = {'g': g, 'alto': alto, 'basso': basso, 'riv': riv, 'cornice': cornice, 'did': did, 'fine': fine,
             **{f'p{i}': p_html(*x) for i, x in enumerate(passi)}}
    render({f'{nome}-{k}': v for k, v in items.items()}, W / 'png'); P = lambda k: str(W / 'png' / f'{nome}-{k}.png')
    ovs = [(P('g'), 0, GANCIO, 0, 0.25), (P('alto'), GANCIO - 0.25, t_riv, 0.25, 0.3)]
    if 'orologio' not in r:                               # con l'orologio la sfumatura in basso è già nei fotogrammi
        ovs.append((P('basso'), GANCIO - 0.25, t_riv, 0.3, 0.3))
    for i in range(len(passi)):
        s = GANCIO + i * passo
        ovs.append((P(f'p{i}'), s, s + passo, 0.2 if i else 0.3, 0.15))
    ovs += [(P('riv'), t_riv, t_app, 0.35, 0.25), (P('cornice'), t_app, t_fine + 0.3, 0, 0), (P('did'), t_app, t_fine + 0.3, 0.3, 0),
            (P('fine'), t_fine, tot - LOOP, 0.35, 0.3), (P('g'), tot - LOOP, tot, 0.3, 0)]
    tic = []
    if 'orologio' in r:                                   # un tic ogni 5 minuti dell'orologio, sempre più fitti
        (h0, m0), (h1, m1), _ = r['orologio']; a0, b0 = h0 * 60 + m0, h1 * 60 + m1
        d = t_riv - GANCIO - 0.4
        tic = [('tic', GANCIO + d * ((m - a0) / (b0 - a0)) ** (1 / 1.7), 0.35) for m in range(a0 + 5, b0 + 1, 5)]
    suoni = tic + [('clepsi_tocco_mattina', GANCIO + i * passo, 0.5) for i in range(len(passi))] + [('clepsi_notifica', t_riv + 0.1, 0.7)] \
            + [(s, t_app + t, 1.0) for s, t in TOCCHI]
    out = W / f'{nome}.mp4'
    overlay(str(base), ovs, str(out), audio=str(suoni_wav(nome, suoni, tot)))
    cop = ROOT / 'copertine' / f'{nome}.jpg'
    ff(['-ss', f'{GANCIO / 2:.2f}', '-i', str(out), '-frames:v', '1', '-q:v', '2', str(cop)])
    return out, tot

if __name__ == '__main__':
    for n in sys.argv[1:] or list(REEL):
        o, t = reel(n, REEL[n]); print(o, round(t, 2))
