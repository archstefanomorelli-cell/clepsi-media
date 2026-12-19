// Risposte nei thread di Instagram: controllo da eseguire con javascript_tool sulla pagina
// /p/<codice>/c/<id della replica>/, DOPO averla caricata e PRIMA di premere «Pubblica».
// Va rimesso a ogni pagina (ricaricando si perde). Metodo completo in STATO.md, «Risposte nei thread di Instagram».
// Metti in window.__parent l'id del NOSTRO commento principale (tra virgolette: come numero verrebbe arrotondato).
// Se la richiesta non punta a quel commento, l'invio viene bloccato e non esce niente.
window.__parent = 'ID_DEL_NOSTRO_COMMENTO';
window.__log = [];
const s0 = XMLHttpRequest.prototype.send;
XMLHttpRequest.prototype.send = function (b) {
  if (typeof b === 'string' && /Comment\w*Mutation/.test(b)) {
    const v = new URLSearchParams(b).get('variables') || '';
    const ok = v.includes('"replied_to_comment_fbid":"' + window.__parent + '"');
    window.__log.push({ ok });
    if (!ok) { this.abort(); return; }
  }
  return s0.apply(this, arguments);
};
'controllo attivo';
// Dopo «Pubblica» e 10-20 secondi: window.__log deve dire ok: true, e la risposta deve comparire una volta sola in
// /api/v1/media/<id del post>/comments/<id del nostro commento>/child_comments/ (intestazione X-IG-App-ID 936619743392459).
