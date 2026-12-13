# Mijn startpagina

Een persoonlijke startpagina met tegels in groepen, vergelijkbaar met Symbaloo, maar zonder reclame, zonder account en zonder trackers. Het is één HTML-bestand en draait op GitHub Pages.

- **Live pagina**: `https://tuguntke.github.io/signpost/` (werkt pas als GitHub Pages aanstaat, zie hieronder)
- **Repo (broncode)**: `https://github.com/Tuguntke/signpost`. Dit is níet de pagina zelf.

## Wat het doet

1. Alle tegels staan op één pagina, in groepen met een kopje (bijvoorbeeld *AI-assistenten*, *Bouwen & code*). Kleine groepen staan naast elkaar.
2. De tegels zijn zo groot mogelijk zolang alles op het scherm past, maximaal 104 pixels breed. Bij veel tegels worden ze kleiner, tot 56 pixels. Past het dan nog niet, dan scrol je.
3. Elke tegel is een wit vlak met een groot logo en een korte naam eronder (Symbaloo-stijl). De beschrijving staat in de tooltip en telt mee bij het zoeken. Een klik opent de site in een nieuw tabblad.
4. **Rechtsklik** op een tegel (op een telefoon: lang indrukken) opent direct het venster om de naam, de link, de beschrijving of het logo te wijzigen, ook buiten Bewerken.
5. Het zoekveld zoekt in alle tegels. Met `/` spring je naar het zoekveld, Enter opent het eerste resultaat.
6. Onder **Bewerken** voeg je tegels en groepen toe, wijzig je ze of verwijder je ze. Je kiest een kleur (gebruikt voor de letters als er geen logo is), een korte beschrijving, eventueel een eigen logo-adres, sleept tegels in een andere volgorde of naar een andere groep, en kunt een verwijdering ongedaan maken.

In `links.json` heten groepen nog `themes`, zodat bestaande bestanden blijven werken.

### Logo's

De logo's van de huidige tegels staan als bestanden in de map `icons/` van deze repo (merklogo's als SVG uit de open pakketten simple-icons en LobeHub Icons, een paar uitsneden uit de Symbaloo-webmix, en lettertegels waar geen goed logo was). Die laden altijd, ook offline, en er gaat geen verzoek naar andere sites. In `links.json` staat dan bijvoorbeeld `"icon": "icons/t1.svg"`.

Voor tegels zonder eigen logo haalt de pagina het logo rechtstreeks bij de site op: eerst `/apple-touch-icon.png`, daarna `/favicon.ico`. Veel sites blokkeren dat of hebben die bestanden niet. Dan verschijnen letters. Er zit geen externe logodienst tussen, zoals die van Google of DuckDuckGo. Zo'n dienst zou de lijst van al je sites te zien krijgen. Per site onthoudt de browser wat werkte. Werkte niets, dan probeert hij het na een dag opnieuw. Vindt de pagina geen logo of een verkeerd logo, vul dan bij de tegel een **Logo-adres** in: een https-adres van een afbeelding, of `icons/<naam>` voor een bestand dat je zelf in de map `icons/` zet. Dat komt in `links.json` als `icon`. Een beschrijving komt in `links.json` als `desc`.

## Waar je tegels staan

- Het bestand **`links.json`** in deze repo is de gedeelde versie. Elk apparaat dat de pagina opent, laadt dit bestand.
- Een wijziging die je in de pagina maakt, staat eerst **alleen op dat apparaat** (in de browser, `localStorage`). Onderaan zie je dan *Je wijzigingen staan alleen op dit apparaat*.
- Om een wijziging op al je apparaten te krijgen: kies **Op al je apparaten zetten** → **Kopiëren** → open `links.json` op GitHub (potloodje, ingelogd) → selecteer alles, plak en kies **Commit changes**. Na een paar minuten is de nieuwe versie overal te zien.
- Je kunt `links.json` ook rechtstreeks op GitHub bewerken. Apparaten zonder eigen lokale wijzigingen nemen de nieuwe versie vanzelf over.
- Heeft een apparaat eigen wijzigingen terwijl `links.json` intussen is veranderd, dan meldt de pagina dat. Je kiest dan zelf: jouw versie op GitHub zetten, of **Gebruik versie van GitHub**.
- **Back-up** (onder Bewerken) geeft al je tegels als tekst om te kopiëren of terug te zetten. Daarmee neem je ook tegels over uit de eerdere versie op claude.ai.

**Privacy**: de pagina zelf stuurt niets naar een server en laadt geen lettertypen of scripts van andere sites. Voor de logo's vraagt de browser bij elke site in je lijst één afbeelding op, zonder te vermelden waar het verzoek vandaan komt (no-referrer). Die site ziet dan wel je IP-adres. Wel zijn de repo en `links.json` openbaar: iedereen kan je tegels lezen. Zet er dus geen geheime links in (bijvoorbeeld links met een toegangscode).

## GitHub Pages aanzetten (eenmalig)

1. Ga naar `https://github.com/Tuguntke/signpost` → **Settings** → **Pages**.
2. Kies bij *Build and deployment* → *Source*: **Deploy from a branch**, branch **main**, map **/ (root)** en klik op **Save**.
3. Na een à twee minuten staat de pagina op `https://tuguntke.github.io/signpost/`.

De repo is openbaar, want GitHub Pages werkt bij een gratis GitHub-account alleen voor openbare repo's.

## Instellen als startpagina in Chrome

**Instellingen** → **Bij opstarten** → **Specifieke pagina of reeks pagina's openen** → **Een nieuwe pagina toevoegen** → `https://tuguntke.github.io/signpost/`.
Naar een groep springen kan met de groep achter een `#`, bijvoorbeeld `…/signpost/#ai-assistenten`.

## Op je telefoon installeren

- **Android (Chrome)**: open de pagina → menu (⋮) → **Toevoegen aan startscherm** of **App installeren**.
- **iPhone (Safari)**: open de pagina → deelknop → **Zet op beginscherm**.

## Beperkingen

- Niet elke site heeft een logo op de standaardplek. Dan staan er letters, of je vult zelf een logo-adres in.
- Logo's worden niet offline bewaard door de pagina, alleen door de gewone browsercache.
- Synchroniseren gaat via `links.json` op GitHub, dus met een paar handelingen en niet automatisch. Een automatische koppeling met bijvoorbeeld Google Drive vraagt een login en een eigen Google-sleutel.
- Na een commit duurt het een paar minuten voordat GitHub Pages de nieuwe `links.json` toont.

## Techniek

Eén `index.html` met inline CSS en JavaScript, zonder bouwstap of externe bibliotheken. Verder `manifest.json` en `sw.js` (PWA; netwerk eerst, offline de laatst bewaarde versie), `links.json` (de tegels) en iconen. Wijzigingen per versie staan in [CHANGELOG.md](CHANGELOG.md).
