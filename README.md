# Linkwijzer

Linkwijzer is een persoonlijke startpagina met tegels in groepen, vergelijkbaar met Symbaloo, maar zonder reclame, zonder account en zonder trackers. Het is één HTML-bestand en draait op GitHub Pages.

- **Live pagina**: `https://tuguntke.github.io/linkwijzer/` (werkt pas als GitHub Pages aanstaat, zie hieronder)
- **Repo (broncode)**: `https://github.com/Tuguntke/linkwijzer`. Dit is níet de pagina zelf.

## Wat het doet

1. Tegels staan in **tabbladen** (Home, CE Next N2, HvA, Minor MMCI, Vabok 4, AI) en binnen een tabblad in groepen met een kopje, op alfabet. Kleine groepen staan naast elkaar. De pagina onthoudt welk tabblad je het laatst open had. De tabbladen staan op één regel; passen ze niet, dan schuif je de regel opzij (een vervaagde rand laat zien dat er meer is). Wisselen kan door op een tabblad te tikken, door over de tegels te **vegen** (naar links = volgend tabblad, naar rechts = vorig) of met de pijltjestoetsen als een tabblad de focus heeft.
2. **Eén raster, zoals in Symbaloo**: alle groepen staan onder elkaar in hetzelfde raster, dus alle vakjes staan in dezelfde kolommen. Hoeveel kolommen dat zijn, hangt af van de breedte van je scherm; de tegels worden net zo groot gemaakt dat de kolommen de hele breedte vullen (op een gewone telefoon vijf naast elkaar). Elke groep eindigt met precies **één leeg vakje**. **Klik op dat lege vakje** (ook buiten Bewerken) om een link toe te voegen (zie *Link toevoegen*). Een nieuwe tegel komt op zijn **alfabetische plek** in de groep. Heb je de groep zelf geordend, dan komt hij vóór de eerste tegel die alfabetisch na hem komt en schuiven de tegels daarna één vakje op. Tegels staan standaard op alfabet. **Slepen** kan altijd, ook buiten Bewerken: klik, houd vast en laat los op een andere tegel (die twee ruilen van plek) of op het lege vakje (de tegel gaat achteraan). Die volgorde blijft dan vast. Een verwijderde tegel laat geen gat achter. *Op alfabet zetten* bij een groep (Bewerken → Wijzigen) zet hem weer op alfabet.
3. De tegels zijn zo groot mogelijk zolang alles op het scherm past, maximaal 104 pixels. Ze worden niet kleiner dan 84 pixels (op een telefoon 64), zodat de namen leesbaar blijven. Past het dan nog niet, dan scrol je.
4. Elke tegel is een wit vlak met een groot logo en een korte naam eronder (Symbaloo-stijl). De beschrijving staat in de tooltip en telt mee bij het zoeken. Een klik opent de site in een nieuw tabblad.
5. **Rechtsklik** op een tegel (op een telefoon: lang indrukken) opent direct het venster om de naam, de link, de beschrijving of het logo te wijzigen, ook buiten Bewerken.
6. Het zoekveld zoekt in alle tegels van alle tabbladen. Met `/` spring je naar het zoekveld, Enter opent het eerste resultaat.
7. Onder **Bewerken** (het potlood naast de zoekbalk; tijdens bewerken een vinkje om te stoppen) voeg je tegels, groepen en tabbladen toe (een groep verplaats je naar een ander tabblad via **Wijzigen** bij het kopje), wijzig je ze of verwijder je ze. Je kiest een kleur (gebruikt voor de letters als er geen logo is), een korte beschrijving, eventueel een eigen logo-adres, sleept een tegel naar een ander vakje (ook een leeg vakje of een vakje in een andere groep; op een bezet vakje ruilen de tegels), en kunt een verwijdering ongedaan maken.

In `links.json` heten groepen nog `themes`, zodat bestaande bestanden blijven werken. Tabbladen staan in `tabs` en elke groep heeft een `tab`. Een bestand zonder `tabs` werkt nog steeds; dan zijn er geen tabbladen. Een tegel kan `pos` hebben: zijn plaats in de volgorde van de groep. Zonder `pos` staan tegels op alfabet. `cols` en `rows` bij een groep (uit versie 1.11–1.13) worden genegeerd en bij de eerstvolgende wijziging weggelaten.

Een link mag ook met `http://` beginnen (voor een router of een oude site zonder https). Typ je geen `http://`, dan wordt het `https://`.

### Lokale tegels (alleen op dit apparaat)

Gewone inlogpagina's (bank, verzekering, NAS en dergelijke) mogen in `links.json`: zonder inloggen geven ze geen toegang. Links die zelf toegang geven (met een toegangscode, token of deelsleutel) of die je om een andere reden niet openbaar wilt hebben, staan **niet** in `links.json`, maar in een apart bestand dat je zelf bewaart (`Linkwijzer lokale tegels.json`). Zet het op elk apparaat via **Bewerken → Lokale tegels → Bestand kiezen → Opslaan**. Daarna verschijnen die tegels gewoon in hun tabblad en groep, met een oranje stip. Ze gaan nooit naar GitHub en zitten niet in de Back-up. Wijzigen of wissen doe je in hetzelfde venster. Rechtsklik op een lokale tegel opent dus niet het tegelvenster.

### Link toevoegen

1. Klik op het lege vakje van een groep.
2. Typ een **adres** (bijvoorbeeld `buienradar.nl`) of een **zoekwoord** (bijvoorbeeld `buienradar`). Bij een zoekwoord opent **Zoeken** (of Enter) Google in een nieuw tabblad; op Android in de Chrome-app. Heb je het adres al gekopieerd, kies dan **Plakken**.
3. Linkwijzer vult de naam in (uit het adres, of uit de paginatitel) en laat zien welk logo het vindt.
4. Controleer naam en korte beschrijving en kies **Opslaan**.

**Vanaf de pagina zelf** gaat het sneller, en dan komen naam en beschrijving van de pagina:
- **Android** (Linkwijzer als app geïnstalleerd): open de pagina in Chrome → **Delen** → **Linkwijzer**. Heb je net in Linkwijzer op *Zoeken* gedrukt, dan komt de tegel in die groep (een uur lang onthouden); anders in de groep die open stond.
- **Computer**: sleep in het toevoegvenster onder *Sneller toevoegen vanaf een website* de knop **+ Linkwijzer** naar je bladwijzerbalk. Klik erop als je op een pagina bent die je wilt toevoegen. De titel en de omschrijving (`<meta name="description">`) van de pagina gaan mee.

Linkwijzer zelf kan de inhoud van andere sites niet lezen: browsers blokkeren dat (CORS), en een zoek- of metadatadienst zou je links te zien krijgen of een sleutel vragen. Laat je de beschrijving leeg, dan vult de workflow *Logo's zoeken* hem aan met de omschrijving van de site zodra de tegel op GitHub staat (zie *Logo's*).

### Logo's

De logo's van de huidige tegels staan als bestanden in de map `icons/` van deze repo (merklogo's als SVG uit de open pakketten simple-icons en LobeHub Icons, een paar uitsneden uit de Symbaloo-webmix, en lettertegels waar geen goed logo was). Die laden altijd, ook offline, en er gaat geen verzoek naar andere sites. In `links.json` staat dan bijvoorbeeld `"icon": "icons/t1.svg"`.

**Automatisch logo zoeken**: na elke wijziging van `links.json` draait op GitHub de workflow *Logo's zoeken*. Die kijkt bij elke tegel zonder logo eerst of er in `icons/` al een logo van die site (of van de hoofdsite, bijvoorbeeld `www.ing.nl` voor `mijn.ing.nl`) staat. Zo niet, dan opent GitHub de pagina en kiest het beste logo dat de site zelf aanbiedt (apple-touch-icon, de iconen uit het webmanifest, `<link rel="icon">`, daarna `/apple-touch-icon.png` en `/favicon.ico`). Dat logo komt als `icons/f-<site>.webp` (maximaal 128 pixels) in de repo, en de tegel krijgt `icon`. Heeft zo'n nieuwe tegel nog geen korte beschrijving, dan neemt de workflow de omschrijving van de pagina over (`<meta name="description">` of `og:description`, ingekort tot 120 tekens) als `desc`. Dit gebeurt op de servers van GitHub, niet vanaf jouw apparaat, en zonder logodienst ertussen. Duurt meestal een à twee minuten; met een GitHub-sleutel haalt de pagina het logo daarna vanzelf op, anders zie je het na een paar minuten (GitHub Pages). Vindt GitHub niets (sommige sites weigeren robots), dan blijven er letters staan en probeert GitHub het na 7 dagen opnieuw; je kunt dan zelf een logo-adres invullen onder **Meer opties**. Lokale tegels krijgen geen automatisch logo, want die gaan niet naar GitHub.

Voor tegels zonder eigen logo haalt de pagina in de tussentijd het logo rechtstreeks bij de site op: eerst `/apple-touch-icon.png`, daarna `/favicon.ico`. Veel sites blokkeren dat of hebben die bestanden niet. Dan verschijnen letters. Er zit geen externe logodienst tussen, zoals die van Google of DuckDuckGo. Zo'n dienst zou de lijst van al je sites te zien krijgen. Per site onthoudt de browser wat werkte. Werkte niets, dan probeert hij het na een dag opnieuw. Vindt de pagina geen logo of een verkeerd logo, vul dan bij de tegel een **Logo-adres** in: een https-adres van een afbeelding, of `icons/<naam>` voor een bestand dat je zelf in de map `icons/` zet. Dat komt in `links.json` als `icon`. Een beschrijving komt in `links.json` als `desc`.

## Waar je tegels staan

- Het bestand **`links.json`** in deze repo is de gedeelde versie. Elk apparaat dat de pagina opent, laadt dit bestand.
- Een wijziging die je in de pagina maakt, staat eerst **alleen op dat apparaat** (in de browser, `localStorage`). Onderaan zie je dan *Je wijzigingen staan alleen op dit apparaat*.
- **Automatisch opslaan (aanbevolen)**: geef elk apparaat één keer een GitHub-sleutel via **Bewerken → Automatisch opslaan**. Daarna gaat elke wijziging na anderhalve seconde vanzelf naar `links.json` (een commit op `main`), en leest dat apparaat `links.json` rechtstreeks via de GitHub-API, dus zonder de vertraging van GitHub Pages. Maak de sleutel op github.com → *Settings → Developer settings → Fine-grained tokens* (of de link in het venster): alleen repo `linkwijzer`, alleen **Contents: Read and write**, met een vervaldatum. Maak hem op de telefoon zelf aan, dan hoef je niets tussen apparaten over te zetten. Zijn op twee apparaten tegelijk wijzigingen gemaakt, dan vraagt de pagina welke versie je wilt houden. Een verlopen of ingetrokken sleutel wordt gemeld; de pagina valt dan terug op `links.json` van GitHub Pages. **Ontkoppelen** wist de sleutel uit de browser; intrekken doe je op GitHub.
- Zonder sleutel: kies **Op al je apparaten zetten** → **Kopiëren** → open `links.json` op GitHub (potloodje, ingelogd) → selecteer alles, plak en kies **Commit changes**. Na een paar minuten is de nieuwe versie overal te zien.
- Je kunt `links.json` ook rechtstreeks op GitHub bewerken. Apparaten zonder eigen lokale wijzigingen nemen de nieuwe versie vanzelf over.
- Heeft een apparaat eigen wijzigingen terwijl `links.json` intussen is veranderd, dan meldt de pagina dat. Je kiest dan zelf: jouw versie op GitHub zetten, of **Gebruik versie van GitHub**.
- **Back-up** (onder Bewerken) geeft al je tegels als tekst om te kopiëren of terug te zetten. Daarmee neem je ook tegels over uit de eerdere versie op claude.ai.

**Privacy**: de pagina zelf stuurt niets naar een server (behalve, als je automatisch opslaan aanzet, je tegels en de sleutel naar api.github.com) en laadt geen lettertypen of scripts van andere sites. Voor de logo's vraagt de browser bij elke site in je lijst één afbeelding op, zonder te vermelden waar het verzoek vandaan komt (no-referrer). Die site ziet dan wel je IP-adres. Ook bij het openen van een tegel geeft de pagina niet mee dat je van Linkwijzer komt (geen *referrer*); dat voorkomt ook dat een inlogpagina je terugstuurt naar Linkwijzer in plaats van naar de site zelf. Wel zijn de repo en `links.json` openbaar: iedereen kan je tegels lezen. Zet er dus geen geheime links in (bijvoorbeeld links met een toegangscode).

## GitHub Pages aanzetten (eenmalig)

1. Ga naar `https://github.com/Tuguntke/linkwijzer` → **Settings** → **Pages**.
2. Kies bij *Build and deployment* → *Source*: **Deploy from a branch**, branch **main**, map **/ (root)** en klik op **Save**.
3. Na een à twee minuten staat de pagina op `https://tuguntke.github.io/linkwijzer/`.

De repo is openbaar, want GitHub Pages werkt bij een gratis GitHub-account alleen voor openbare repo's.

## Instellen als startpagina in Chrome

**Instellingen** → **Bij opstarten** → **Specifieke pagina of reeks pagina's openen** → **Een nieuwe pagina toevoegen** → `https://tuguntke.github.io/linkwijzer/`.
Naar een tabblad of groep springen kan met de naam achter een `#`, bijvoorbeeld `…/linkwijzer/#hva` of `…/linkwijzer/#ai-assistenten`.

## Op je telefoon installeren

- **Android (Chrome)**: open de pagina → menu (⋮) → **Toevoegen aan startscherm** of **App installeren**. Als app opent een tegel de site in de gewone Chrome-app, niet in het venster van Linkwijzer (behalve adressen met een `#` erin). En Linkwijzer staat dan in het menu **Delen** van Chrome, om een pagina als tegel toe te voegen.
- **iPhone (Safari)**: open de pagina → deelknop → **Zet op beginscherm**.

## Beperkingen

- Niet elke site heeft een logo op de standaardplek. Dan staan er letters, of je vult zelf een logo-adres in.
- Logo's worden niet offline bewaard door de pagina, alleen door de gewone browsercache.
- Zonder GitHub-sleutel gaat synchroniseren met kopiëren en plakken. Met sleutel automatisch, maar de sleutel geeft schrijfrechten op de hele repo `linkwijzer` (GitHub kan het niet tot één bestand beperken). Wie de sleutel uit je browser haalt, kan dus ook `index.html` wijzigen. Gebruik daarom alleen *Contents* en een vervaldatum, en trek een sleutel in als een apparaat kwijt is.
- Lokale tegels worden niet gesynchroniseerd: die gaan nooit naar GitHub.
- Na een commit duurt het een paar minuten voordat GitHub Pages de nieuwe `links.json` toont.

## Controles

- **Links** (wekelijks, maandagochtend): GitHub Actions controleert alle links in `links.json` en zet de uitkomst in de issue **Linkcontrole** (dood, onbereikbaar, geblokkeerd). Veel sites (ChatGPT, banken, HvA-systemen) weigeren robots of vragen inloggen; die staan onder *geblokkeerd* en zijn niet per se kapot. Alleen *dood* (404/410 of domein bestaat niet) is een sterk signaal. Handmatig starten: tabblad **Actions** → *Linkcontrole* → **Run workflow**.
- **Logo's** (na elke wijziging van `links.json`): workflow *Logo's zoeken*, zie *Logo's*. Handmatig: **Actions** → *Logo's zoeken* → **Run workflow**.
- Lokale tegels worden niet gecontroleerd: die staan alleen op je apparaat.

## Techniek

Eén `index.html` met inline CSS en JavaScript, zonder bouwstap of externe bibliotheken. Verder `manifest.json` en `sw.js` (PWA; netwerk eerst, offline de laatst bewaarde versie), `links.json` (de tegels) en iconen. Wijzigingen per versie staan in [CHANGELOG.md](CHANGELOG.md).

## Huisstijl

Linkwijzer volgt sinds 1.10.0 de huisstijl die je in **MemoMax** kiest (Instellingen → Vormgeving): kleuren, letters, hoeken, schaduw, het matglas en het achtergrondmotief van een eigen huisstijl. Kies je in MemoMax een andere huisstijl, dan verandert Linkwijzer mee.

Zo werkt het: MemoMax schrijft de gekozen huisstijl in `thema.json` in deze repo (met de GitHub-sleutel van MemoMax, die daarvoor ook toegang tot deze repo moet hebben: *Contents* lezen en schrijven). Linkwijzer leest `thema.json` bij het openen: met een GitHub-sleutel op het apparaat via de GitHub-API (meteen actueel), anders via GitHub Pages (na een paar minuten). De laatst bekende huisstijl blijft op het apparaat bewaard, zodat de pagina direct goed verschijnt en ook zonder verbinding werkt. Zonder `thema.json` geldt het standaardthema MemoMax: pastelverloop roze naar teal, diep teal (`#1F4E57`), terracotta (`#B4573A`) als actiekleur, Nunito, pilvormige knoppen en hoeken van 18 px.

Veiligheid: alleen bekende CSS-variabelen komen over, en waarden met `url(`, accolades, puntkomma's of `@` worden genegeerd. Het motief gaat door hetzelfde strenge filter als in MemoMax (alleen vormen, geen scripts, links of tekst) en wordt alleen als achtergrondafbeelding getoond. `thema.json` staat in een openbare repo; er staat alleen vormgeving in.

Bij een donkere huisstijl (bijv. HvA) staan logo's op een wit vlakje, anders vallen donkere logo's weg. Met *minder transparantie* in het besturingssysteem vervalt het glas. Op een scherm smaller dan 700 px staat de kop niet vast bovenaan.

Het logo is een eigen ontwerp: een wegwijzer boven golvend water (`signpost.svg`, met PNG's in 180, 192 en 512 px en een *maskable* variant voor Android); het is niet aangepast aan MemoMax. Na een nieuw logo: geef de bestanden een nieuwe naam, anders kan een browser of een geïnstalleerde app het oude logo uit de cache blijven tonen. Een al geïnstalleerde app pakt een nieuw icoon soms pas op na verwijderen en opnieuw installeren.

Lettertypen: dezelfde als in MemoMax (Nunito, Open Sans, Work Sans, Jost, Fraunces, Playfair Display, Lora; latin en latin-ext, variabel). Ze staan zelf in de map `fonts/`, onder de SIL Open Font License 1.1 (zie `fonts/OFL-*.txt`); de browser laadt alleen de letters die de huisstijl gebruikt. Er wordt niets van Google Fonts geladen. De iconen (potlood, vinkje) komen uit Google Material Symbols Outlined: een deelbestand van een paar honderd bytes met alleen de gebruikte tekens (`fonts/material-symbols-outlined-sub.woff2`, Apache 2.0, zie `fonts/Apache-MaterialSymbols.txt`). Een nieuw icoon vraagt een nieuw deelbestand (tekens via hun codepunt, bijvoorbeeld `&#xe3c9;` voor edit).

## Tijdelijk: passkey-test

`https://tuguntke.github.io/linkwijzer/passkey-test.html` test of passkeys op een apparaat een sleutel voor versleuteling kunnen leveren (PRF). Maak op het eerste apparaat een proef-passkey, log er op elk apparaat mee in en vergelijk de code. De pagina verstuurt niets; verwijder na de test de passkey *Linkwijzer test* uit je wachtwoordbeheerder. De pagina gaat weg zodra de keuze voor accounts is gemaakt.
