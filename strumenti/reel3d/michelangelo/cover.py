import base64
from playwright.sync_api import sync_playwright
from shot import open_page
with sync_playwright() as p:
    b,pg=open_page(p)
    pg.evaluate("seek(9.9)")
    pg.evaluate("()=>{['t1','t2','t3','t4','t5','marchio','count','n1','n2','app','veil','scrim'].forEach(i=>document.getElementById(i).style.opacity=0)}")
    pg.evaluate("""()=>{const d=document.createElement('div');d.innerHTML=`<div style="position:absolute;inset:0 0 auto 0;height:900px;background:linear-gradient(#0B0B0D 0,#0B0B0D 60%,#0B0B0D00)"></div><div style="position:absolute;left:90px;top:300px;width:900px;color:#F6F5F1"><div style="display:flex;align-items:center;justify-content:space-between"><span style="font:700 32px DMS;letter-spacing:.14em;text-transform:uppercase;color:#D4FF3A">Michelangelo a San Pietro</span><svg width="46" height="46" viewBox="0 0 22 22"><circle cx="11" cy="11" r="9.5" fill="none" stroke="#D4FF3A" stroke-width="1.6"/><path d="M11 1.5A9.5 9.5 0 0 0 11 20.5Z" fill="#D4FF3A"/></svg></div><div style="font:800 96px/.98 Bric;letter-spacing:-.04em;margin-top:22px">17 anni di lavoro.<br><span style="color:#D4FF3A">Senza stipendio.</span></div></div>`;document.body.appendChild(d);}""")
    # torre piu' vicina: inquadra la testa e il rosso
    pg.evaluate("()=>{const g=document.getElementById('gl');g.style.transformOrigin='540px 640px';g.style.transform='translate(0,30px) scale(1.12)'}")
    pg.screenshot(path='copertina-3d-michelangelo.jpg',type='jpeg',quality=94)
    b.close()
