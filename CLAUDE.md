# Werkafspraken voor Claude in deze repo

- Taal: Nederlands, kort en feitelijk. Verzin niets; meld wat niet getest is.
- Eén `index.html` zonder bouwstap en zonder externe scripts of lettertypen (privacy).
- Bij elke wijziging: `APP_VERSION` in `index.html` en `CACHE` in `sw.js` ophogen, `CHANGELOG.md` bijwerken, en README.md als gedrag of beheer verandert.
- Test in Chromium via een lokale webserver (`python3 -m http.server`), want `fetch('links.json')` werkt niet via `file://`.
- `links.json` bevat de tegels van de gebruiker: niet ongevraagd wijzigen. De opbouw (`{v:1,tabs?:[{id,name}],themes:[{id,name,tab?,tiles:[{id,name,url,color,label?,icon?,desc?}]}]}`) moet blijven werken met bestaande bestanden, ook zonder `tabs`.
- De repo is openbaar: privé-links (bank, gezondheid, NAS, router, SharePoint, Claude-artifacts, links met tokens) nooit in `links.json`; die horen in het lokale bestand van de gebruiker (Lokale tegels).
- `thema.json` wordt door MemoMax geschreven (huisstijl, zie README): niet met de hand of ongevraagd wijzigen. Signpost moet ook zonder dit bestand werken (dan het standaardthema MemoMax).
