# Il cliente vorrebbe · case a blocchi (Blender)
Serve: `pip install bpy --break-system-packages`, playwright con Chromium, ffmpeg, numpy, pillow.
- `casa.py`: forme (funzioni x,y,z → materiale), quartiere, luce. Prova veloce: `python3 casa.py coppa /tmp/p.png 30 8`
- `puntate/<nome>.json`: case e frasi. La frase compare prima del cambio di forma.
- `python3 anima.py puntate/<nome>.json render` (circa 40 minuti con 2 processori, riprende se interrotto), poi `monta`.
- `monta.py`: testi nello stile di Clepsi, camera a mano, suoni (usa `../scene/fai_reel.py`), chiusura, copertina.
