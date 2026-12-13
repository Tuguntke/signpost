# Werkafspraken voor Claude in deze repo

- Taal: Nederlands, kort en feitelijk. Verzin niets; meld wat niet getest is.
- Eén `index.html` zonder bouwstap en zonder externe scripts of lettertypen (privacy).
- Bij elke wijziging: `APP_VERSION` in `index.html` en `CACHE` in `sw.js` ophogen, `CHANGELOG.md` bijwerken, en README.md als gedrag of beheer verandert.
- Test in Chromium via een lokale webserver (`python3 -m http.server`), want `fetch('links.json')` werkt niet via `file://`.
- `links.json` bevat de tegels van de gebruiker: niet ongevraagd wijzigen. De opbouw (`{v:1,themes:[{id,name,tiles:[{id,name,url,color,label?,icon?,desc?}]}]}`) moet blijven werken met bestaande bestanden.
