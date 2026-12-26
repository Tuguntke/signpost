# Werkafspraken voor Claude in deze repo

- Taal: Nederlands, kort en feitelijk. Verzin niets; meld wat niet getest is.
- Eén `index.html` zonder bouwstap en zonder externe scripts of lettertypen (privacy).
- Bij elke wijziging: `APP_VERSION` in `index.html` en `CACHE` in `sw.js` ophogen, `CHANGELOG.md` bijwerken, en README.md als gedrag of beheer verandert.
- Test in Chromium via een lokale webserver (`python3 -m http.server`), want `fetch('links.json')` werkt niet via `file://`.
- `links.json` bevat de tegels van de gebruiker: niet ongevraagd wijzigen. De opbouw (`{v:1,tabs?:[{id,name}],themes:[{id,name,tab?,tiles:[{id,name,url,color,label?,icon?,desc?}]}]}`) moet blijven werken met bestaande bestanden, ook zonder `tabs`.
- De repo is openbaar. Gewone inlogpagina's (bank, verzekering, gezondheid, NAS, router, SharePoint, Claude-projecten en dergelijke) mogen in `links.json`: de gebruiker heeft daar bewust voor gekozen (december 2026), dus niet melden of verplaatsen. Wat er nooit in mag: links die zelf toegang geven, zoals links met een toegangscode, token, sessie- of deelsleutel, of tijdelijke inlogadressen (OAuth met `state`/`nonce`/`code`). Die horen in het lokale bestand van de gebruiker (Lokale tegels).
- `thema.json` wordt door MemoMax geschreven (huisstijl, zie README): niet met de hand of ongevraagd wijzigen. Linkwijzer moet ook zonder dit bestand werken (dan het standaardthema MemoMax).
