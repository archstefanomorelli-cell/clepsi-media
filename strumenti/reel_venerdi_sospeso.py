"""Reel "Il venerdì, un tocco" (piano del 3-5/12, venerdì 11/12): "Il venerdì, un minuto" (reel/reel-venerdi.mp4)
rimontato in sospeso, come il Tre passi da 17 s. Gancio con la cifra nascosta, notifica delle 18, tocco su «In chiusura»,
rivelazione del margine negli ultimi 3 s, ultimo fotogramma uguale al primo (loop).

Uso: python3 strumenti/reel_venerdi_sospeso.py   → reel/reel-venerdi-tocco.mp4 (solo i suoni dell'app)
"""
import subprocess, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from reel_lib import render_pngs, overlay

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / 'reel' / 'reel-venerdi.mp4'
W = ROOT / 'lavoro' / 'venerdi-tocco'; W.mkdir(parents=True, exist_ok=True)
LIME, NERO = '#D4FF3A', '#0B0B0D'
SEG = [(0.9, 8.6), (9.0, 11.6), (11.6, 15.0)]      # gancio (coperto) + notifica · tocco · sotto la rivelazione
GANCIO, LOOP = 1.5, 0.4

def tit(t):
    p = t.split('*')
    return ''.join(f"<span style='color:{LIME}'>{x}</span>" if i % 2 else x for i, x in enumerate(p))

def main():
    base = W / 'base.mp4'
    fc = ''.join(f'[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[a{i}];' for i, (a, b) in enumerate(SEG))
    fc += ''.join(f'[v{i}][a{i}]' for i in range(len(SEG))) + f'concat=n={len(SEG)}:v=1:a=1[v][a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SRC), '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-crf', '16', '-c:a', 'pcm_s16le', str(base.with_suffix('.mkv'))], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(base.with_suffix('.mkv')), '-map', '0:a', str(W / 'audio.wav')], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(base.with_suffix('.mkv')), '-an', '-c:v', 'copy', str(base)], check=True)
    d = [b - a for a, b in SEG]
    t_a, t_b, t_r = d[0], d[0] + d[1], sum(d)          # fine notifica, fine tocco, fine
    t_riv = t_b
    tot = t_r
    banda = lambda s1, s2: (f"<div style='position:absolute;left:0;top:0;width:1080px;height:430px;background:{NERO}'></div>"
                            f"<div class='b' style='position:absolute;left:80px;top:200px;width:920px;font-size:74px;line-height:1.0;letter-spacing:-.04em'>{s1}<br>"
                            f"<span style='color:{LIME}'>{s2}</span></div>")
    gancio = (f"<div style='position:absolute;inset:0;background:{NERO}'></div>"
              f"<div style='position:absolute;left:80px;top:520px;width:920px'>"
              f"<div class='b' style='font-size:118px;line-height:.98;letter-spacing:-.045em'>{tit('Un tocco il venerdì. *Quanto cambia* il margine?')}</div>"
              f"<div style='margin-top:60px;display:flex;align-items:center;gap:22px;font-size:44px;font-weight:700'>"
              f"<span>Casa sul lago</span><span class='b' style='font-size:64px'>+2.625 €</span><span style='color:#8E8D96'>→</span>"
              f"<span class='b' style='font-size:64px;color:{NERO};background:{LIME};border-radius:20px;padding:0 26px'>?</span></div></div>")
    riv = (f"<div style='position:absolute;inset:0;background:rgba(11,11,13,.97)'></div>"
           f"<div style='position:absolute;left:80px;top:600px;width:920px;display:flex;flex-direction:column;gap:18px'>"
           f"<span style='font-size:40px;font-weight:700;color:#C9C8D0'>Casa sul lago · margine previsto</span>"
           f"<span class='b' style='font-size:130px;line-height:.96;letter-spacing:-.045em'>Da +2.625 €</span>"
           f"<span class='b' style='font-size:130px;line-height:.96;letter-spacing:-.045em;color:{LIME}'>a +11.164 €.</span>"
           f"<span style='font-size:36px;color:#A9A8B2;margin-top:40px'>Un tocco su «In chiusura». Studio e dati di esempio.</span></div>")
    items = {'g': gancio, 'riv': riv, 'b1': banda('Venerdì alle 18:', 'una domanda sola.'), 'b2': banda('La fase è andata avanti?', 'Un tocco.')}
    render_pngs(items, W / 'png'); P = lambda k: str(W / 'png' / f'{k}.png')
    ovs = [(P('g'), 0, GANCIO, 0, 0.25), (P('b1'), GANCIO - 0.25, t_a, 0.25, 0), (P('b2'), t_a, t_riv, 0, 0.2),
           (P('riv'), t_riv, tot - LOOP, 0.3, 0), (P('g'), tot - LOOP, tot, 0.15, 0)]
    out = ROOT / 'reel' / 'reel-venerdi-tocco.mp4'
    overlay(str(base), ovs, str(out), audio=str(W / 'audio.wav'))
    print(out, round(tot, 2))

if __name__ == '__main__':
    main()
