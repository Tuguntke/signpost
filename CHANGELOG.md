# Wijzigingen

## 1.18.1 – 2026-12-26

### Toegevoegd
- **Tijdelijke testpagina voor passkeys** (`passkey-test.html`, niet gelinkt vanuit de app): laat zien of een apparaat uit een passkey een geheime sleutel kan halen (WebAuthn-uitbreiding PRF) en of twee apparaten dezelfde sleutel krijgen. Voorbereiding op eigen accounts met versleutelde opslag. De pagina verstuurt niets. Verwijderen zodra de test klaar is.

## 1.18.0 – 2026-12-26

### Gewijzigd
- **Signpost heet nu Linkwijzer**: in de kop, de teksten, het startscherm en het deelmenu van Android. Reden: er is een ICT-bedrijf voor het onderwijs dat Signpost heet, en de app wordt mogelijk met anderen gedeeld. Het logo en de bestandsnamen ervan (`signpost*.png`, `signpost.svg`) blijven, net als de sleutels in de browseropslag: tegels, lokale tegels en de GitHub-sleutel blijven dus bewaard.
- Het adres wordt `https://tuguntke.github.io/linkwijzer/` zodra de repo is hernoemd. Het oude adres stuurt niet door. Installeer de app daarna opnieuw en sleep de bladwijzer *+ Linkwijzer* opnieuw naar de bladwijzerbalk (de oude verwijst naar het oude adres).

## 1.17.0 – 2026-12-25

### Gewijzigd
- **Tabbladen op één regel** die je opzij schuift, in plaats van over twee regels. Een vervaagde rand laat zien dat er links of rechts nog tabbladen zijn; het actieve tabblad schuift vanzelf in beeld.
- **Tabbladen zien eruit als tabbladen**: afgeronde bovenhoeken, het actieve tabblad hoger, in de kleur van de inhoud eronder en met een gekleurde rand bovenaan, zodat het aan de tegels vastzit. De andere tabbladen zijn half doorzichtig.

### Toegevoegd
- **Vegen** over de tegels wisselt van tabblad: naar links naar het volgende, naar rechts naar het vorige, met een korte schuifbeweging van de inhoud. Alleen bij een duidelijk horizontale veeg (minstens 60 px, binnen 0,8 s), niet tijdens slepen, zoeken of met een venster open.
- Pijltjestoetsen links en rechts wisselen van tabblad als een tabblad de focus heeft.

## 1.16.0 – 2026-12-24

### Gewijzigd
- **Bewerken is een potloodicoon** naast de zoekbalk (tijdens bewerken een vinkje: *Klaar met bewerken*). Zoekbalk en knop staan nu op één regel; de zoekbalk is breder. Het icoon komt uit Google Material Symbols, als eigen deelbestand van 676 bytes in `fonts/` (geen verzoek naar Google).
- **Tegels vullen de breedte**: de tegelmaat wordt zo gekozen dat een heel aantal kolommen precies in de breedte past, in plaats van een vaste maat met lege ruimte rechts. Op een telefoon van 412 px breed staan er nu 5 tegels naast elkaar (was 4, tegel 67 in plaats van 68 px). Wordt een tegel daardoor kleiner dan leesbaar (64 px op een telefoon), dan blijft het een kolom minder: op 360 px breed 4 kolommen.

## 1.15.0 – 2026-12-24

### Toegevoegd
- **Link toevoegen in een paar stappen.** Klik op het lege vakje van een groep. Typ een adres of een zoekwoord. **Zoeken** (of Enter) opent Google in een nieuw tabblad, **Plakken** haalt het adres uit het klembord. Signpost stelt de naam voor, laat het gevonden logo zien en toont de korte beschrijving direct. Daarna **Opslaan**.
- **Delen → Signpost** op Android (als app geïnstalleerd): een pagina in Chrome delen opent het toevoegvenster met adres, naam en beschrijving uit de paginatitel. Ging je zoeken vanuit een groep, dan komt de tegel in die groep.
- **Bladwijzer "+ Signpost"** voor de computer (te slepen vanuit het toevoegvenster): voegt de pagina toe waar je op bent, met titel en omschrijving van die pagina.
- De workflow *Logo's zoeken* vult bij nieuwe tegels zonder beschrijving de omschrijving van de site in (`<meta name="description">` of `og:description`). De pagina neemt die vanzelf over, net als een nieuw logo.

### Gewijzigd
- Een nieuwe tegel komt op zijn **alfabetische plek** in de groep, ook als je op het lege vakje klikt. Heeft de groep een eigen volgorde, dan komt hij vóór de eerste tegel die alfabetisch na hem komt en schuiven de tegels daarna één vakje op.
- **Links openen in de gewone Chrome-app** als Signpost op Android als app is geïnstalleerd. Tot nu toe opende een tegel in een browservenster dat bij Signpost hoort, en kwam je bij het opnieuw openen van Signpost op die site uit. Adressen met een `#` erin openen nog op de oude manier. Op een computer en op een iPhone verandert er niets.

### Opgelost
- Drie tegels wezen naar een eenmalige inlogpagina met verlopen sessiegegevens (`state`, `nonce`, `code_challenge`). Ze wijzen nu naar het vaste adres, afgeleid uit het terugkeeradres in de oude link: Lloydsbank → `https://mijnhypotheek.lloydsbank.nl/`, Centraalbeheer → `https://www.centraalbeheer.nl/mijncb`, CNV → `https://mijn.cnv.nl/`.

## 1.14.0 – 2026-12-23

### Gewijzigd
- **Eén raster voor alle groepen**: de groepen staan onder elkaar en alle vakjes staan in dezelfde kolommen. Het aantal kolommen hangt af van de schermbreedte, niet meer van de groep.
- **Elke groep eindigt met precies één leeg vakje** om een link toe te voegen. Er komen geen hele lege rijen meer bij, en er blijven geen gaten tussen tegels: een verwijderde tegel laat geen gat achter. Versleepte tegels houden hun volgorde.
- Kolommen en rijen per groep zijn vervallen (`cols` en `rows` in `links.json` worden genegeerd en bij de volgende wijziging weggelaten).
- Tegels worden niet kleiner dan 84 pixels (op een telefoon 64), zodat de namen leesbaar blijven; daaronder scrol je.

### Opgelost
- De onderkant van tegelnamen viel weg (bijv. de g van Synology en Planning).

## 1.13.1 – 2026-12-20

### Opgelost
- Een klik op sommige tegels (bijv. Acer service) eindigde op een 404-pagina van GitHub (`tuguntke.github.io/?code=…`). De browser gaf het adres van Signpost mee (*referrer*); de inlogpagina van zo'n site stuurt je na het automatisch inloggen terug naar dat adres in plaats van naar de eigen site. Signpost geeft geen referrer meer mee (`rel="noreferrer"` en `<meta name="referrer" content="no-referrer">`). Daardoor zien sites ook niet meer dat je via Signpost komt.

## 1.13.0 – 2026-12-20

### Gewijzigd
- **Groepen (rubrieken) staan op alfabet** binnen elk tabblad, ook in de keuzelijst Groep van het tegelvenster. Een nieuwe of hernoemde groep komt vanzelf op de goede plek. De knoppen ▲ en ▼ om een groep te verplaatsen zijn vervallen. De volgorde in `links.json` verandert niet.

## 1.12.0 – 2026-12-20

### Gewijzigd
- Tegels zonder vaste plek staan standaard **op alfabet** (Nederlands, hoofdletters maakt niet uit). Wat je zelf versleept of op een leeg vakje zet, blijft staan waar je het neerzet.
- **Slepen kan nu altijd**, ook buiten Bewerken: klik op een tegel, houd vast en laat los op een ander vakje (ook een leeg vakje of een vakje in een andere groep; op een bezet vakje ruilen ze). Gewoon klikken opent de link nog steeds. Niet in zoekresultaten en niet bij lokale tegels.
- Groep → Wijzigen → **Op alfabet zetten** zet een groep weer op alfabet.

## 1.11.0 – 2026-12-20

### Toegevoegd
- **Vaste plekken, zoals in Symbaloo**: elke groep is een raster met vaste vakjes. Lege vakjes zijn zichtbaar als zachte vlakjes. Klik op een leeg vakje (ook buiten Bewerken), vul het adres en de naam in en kies Opslaan; de tegel komt precies op die plek.
- Verwijder je een tegel, dan blijft zijn vakje leeg; de andere tegels schuiven niet op. Er is altijd minstens één leeg vakje. Is een groep vol, dan komt er een lege rij bij.
- In Bewerken sleep je een tegel naar elk vakje, ook een leeg vakje of een vakje in een andere groep. Op een bezet vakje ruilen de twee tegels van plek. ◀ en ▶ in het tegelvenster schuiven een tegel één vakje op.
- Per groep stel je onder **Wijzigen** het aantal **kolommen** (1–12) en het minimale aantal **rijen** in.
- **Logo's zoeken** (`.github/workflows/logos.yml`, `.github/scripts/logos.py`): na elke wijziging van `links.json` zoekt GitHub een logo voor tegels zonder logo. Eerst een bestaand logo in `icons/`, anders het beste logo van de site zelf (apple-touch-icon, webmanifest, `<link rel="icon">`, `/favicon.ico`, zo nodig van de hoofdsite). Het logo komt als `icons/f-<site>.webp` in de repo en de tegel krijgt `icon`. Niets gevonden: na 7 dagen opnieuw (`.github/logos-niet-gevonden.json`).
- Met een GitHub-sleutel kijkt de pagina na het opslaan (na ruim 1 en na 3 minuten) of er logo's zijn bijgekomen. Heeft GitHub alleen logo's toegevoegd terwijl je op dit apparaat verder werkte, dan neemt de pagina die stil over in plaats van te vragen welke versie je wilt houden.

### Gewijzigd
- Tegelvenster: eerst Adres, dan Naam. Beschrijving, logo-adres, letters, kleur en groep staan onder **Meer opties**.
- Op een smal scherm worden de tegels kleiner (tot 44 pixels) en pas daarna krijgt een raster minder kolommen.
- `links.json`: groepen kunnen `cols` en `rows` hebben, tegels `pos` (plek in het raster, 0 = linksboven, dan per rij). Bestanden zonder deze velden werken nog: de tegels vullen dan de eerste vakjes in hun volgorde.

## 1.10.1 – 2026-12-17

### Toegevoegd
- **Wekelijkse linkcontrole** (`.github/workflows/linkcontrole.yml`, `.github/scripts/linkcheck.py`): elke maandag controleert GitHub alle links in `links.json` en zet het rapport in de issue *Linkcontrole*. Wijzigt zelf niets. De pagina is ongewijzigd.

## 1.10.0 – 2026-12-17

### Toegevoegd
- **Huisstijl gekoppeld aan MemoMax**: Signpost volgt de huisstijl die je in MemoMax kiest (kleuren, letters, glas en achtergrondmotief). MemoMax (vanaf 1.83.0) schrijft die in `thema.json`; Signpost leest dat bestand bij het openen en bewaart de laatst bekende huisstijl op het apparaat.
- Alle lettertypen van MemoMax in `fonts/`.
- Bij een donkere huisstijl staan logo's op een wit vlakje.

### Gewijzigd
- Zonder `thema.json` precies het standaardthema van MemoMax: geen eigen motief meer (`motief.svg` verwijderd) en geen glas op de tegels; de kopbalk is matglas zoals in MemoMax.

## 1.9.0 – 2026-12-17

### Gewijzigd
- **Huisstijl MemoMax** in plaats van Hockney: pastelverloop roze naar teal, diep teal voor koppen en knoppen, terracotta als actiekleur, Nunito, pilvormige knoppen, ronde tegels (18 px) met zachte schaduw, en voor elke groepsnaam het isometrische blokje uit MemoMax.
- **Matglas**: kopbalk, tegels en vensters zijn halfdoorzichtig en vervaagd boven een zacht achtergrondmotief (`motief.svg`). Bij *minder transparantie* in het besturingssysteem vervalt het glas.
- De kopbalk blijft op brede schermen vast bovenaan staan; onder 700 px breed niet, omdat hij daar hoog is.
- Lettertype Nunito (`fonts/nunito*.woff2`); Jost is verwijderd. Kleur van de adresbalk en het app-scherm (`manifest.json`) aangepast.
- Het logo is ongewijzigd.

## 1.8.1 – 2026-12-15

- 13 nieuwe logo's in `icons/` (128 pixels, van de sites zelf): ING, Lloyds Bank, Centraal Beheer, Zilveren Kruis, ABP, Epassi (BFNL), CNV, Liander, Vitens, Enphase, MijnGezondheid.net, BENU en OV-chipkaart. Ze vervangen lettertegels.

## 1.8.0 – 2026-12-14

### Toegevoegd
- **Automatisch opslaan op GitHub**: met een eigen GitHub-sleutel per apparaat (fine-grained, alleen repo `signpost`, Contents lezen en schrijven) gaat elke wijziging vanzelf naar `links.json`. Geen kopiëren en plakken meer. In te stellen via Bewerken → Automatisch opslaan, of via de link in *Op al je apparaten zetten*.
- Met sleutel leest de pagina `links.json` via de GitHub-API, dus meteen actueel in plaats van na de paar minuten die GitHub Pages nodig heeft.
- Gelijktijdige wijzigingen op twee apparaten worden herkend; je kiest **Mijn versie op GitHub zetten** of **Gebruik versie van GitHub**. Wijzigingen zonder verbinding worden opgeslagen zodra er weer verbinding is.
- Een verlopen of ingetrokken sleutel wordt gemeld met een knop om een nieuwe in te stellen.

## 1.7.2 – 2026-12-14

- Groepen zonder tegels worden niet meer getoond. In Bewerken blijven ze zichtbaar, zodat je er tegels aan kunt toevoegen.

## 1.7.1 – 2026-12-14

### Opgelost
- Bij installeren als app verscheen soms nog het oude logo. De iconen hadden dezelfde bestandsnaam als het oude logo (`icon-*.png`), zodat de browsercache (GitHub Pages: 10 minuten) en Chrome het oude icoon konden blijven gebruiken. De iconen heten nu `signpost.svg` en `signpost-180/192/512.png`, en de oude bestanden zijn verwijderd.

### Toegevoegd
- Maskable app-icoon (`signpost-maskable-512.png`) voor Android, dat de hele vorm vult. Daardoor komt er geen witte rand om het logo.
- Het Apple-icoon (180 px) heeft geen transparante hoeken meer. iOS rondt de hoeken zelf af, en transparante hoeken werden daar zwart.

## 1.7.0 – 2026-12-13

### Gewijzigd
- Naam: **Signpost** (titel, kopbalk, manifest, README).
- Huisstijl Hockney: achtergrond van zand (#F4EFE4) naar badwater (#E3F1F4), kopbalk diep water (#13456B), witte tegels met een dunne rand (#D6DEE3), hoeken van 6 px, geen schaduwen. Knoppen in zwembadblauw (#0F6E9E). Oranje (#E8613C) alleen voor het actieve tabblad, de focusrand en de knop Klaar.
- Lettertypen Jost (koppen, tabbladen, labels in hoofdletters) en Open Sans (tekst, tegelnamen dun), zelf gehost in `fonts/` (OFL 1.1).
- De overgebleven lettertegels (`icons/l-*.svg`) rustiger: lichte tint van de kleur (16%) met donkere letters in dezelfde kleur, hoeken minder rond.
- Alleen nog een lichte weergave. De donkere modus is vervallen, omdat de huisstijl licht is.

### Toegevoegd
- Logo: een wegwijzer boven golvend water, met één wit en één oranje bord. Gebruikt in de kopbalk en als app-icoon (`icon.svg`, `icon-180/192/512.png`).

## 1.6.2 – 2026-12-13

### Gewijzigd
- 68 tegels die een lettertegel hadden, tonen nu het echte logo van de site (47 bestanden `icons/f-<site>.webp`, 128 pixels). Eenmalig opgehaald via de logodienst van Google en lokaal opgeslagen; de pagina zelf vraagt niets bij Google op.
- Brightspace-tegels tonen het D2L-logo, HvA-systemen het HvA-logo, ICTS Topdesk het TOPdesk-logo, CE Toolkit het Gamma-logo, 21st c. skills het logo van Battelle for Kids (waar P21 in opging).
- Van Dale, Surfspot, Beleidsimpuls, Natuurkunde en Typeset hebben alleen een logo van 32–36 pixels; dat is wat zachter.
- Lettertegel gebleven (site heeft geen bruikbaar logo): OV-chipkaart, Creatief, Womima, TFC, WisFaq, MemoMax.

## 1.6.1 – 2026-12-13

### Opgelost
- Een adres met `#tabblad` opende het eerste tabblad als `links.json` met de tabbladen nog niet geladen was (eerste bezoek na de update).

## 1.6.0 – 2026-12-13

### Toegevoegd
- Tabbladen (weer): `tabs` in `links.json` en `tab` per groep. Tabbladen Home, CE Next N2, HvA, Minor MMCI, Vabok 4 en AI. Laatst gekozen tabblad wordt onthouden; `#tabblad` in het adres opent het. Zoeken werkt over alle tabbladen.
- In Bewerken: **+ Tabblad**, **Tabblad wijzigen** (naam, volgorde, verwijderen als het leeg is) en per groep een keuze voor het tabblad.
- **Lokale tegels**: een aparte lijst die alleen in de browser van dat apparaat staat, nooit in `links.json` of de Back-up. In te laden uit een bestand. Lokale tegels hebben een oranje stip.
- 99 nieuwe tegels uit de Symbaloo-webmixen Home, CE next niveau 2, HvA, Minor MMCI en Vabok 4 Business Services, met korte namen, beschrijvingen en scherpe logo's (simple-icons, LobeHub) of lettertegels. Geen uitsneden uit schermafbeeldingen.

### Gewijzigd
- `http://`-links zijn toegestaan als je `http://` zelf typt (router, sites zonder https). Zonder voorvoegsel blijft het `https://`.
- Groepen ▲▼ verplaatsen binnen het eigen tabblad.

## 1.5.0 – 2026-12-13

### Gewijzigd
- Tegels in Symbaloo-stijl: wit vlak met schaduw op een lichtgrijze achtergrond, groot logo (58% van de tegel), korte naam op één regel. De beschrijving staat niet meer op de tegel, alleen in de tooltip en bij zoeken.
- Tegels maximaal 104 pixels, minimaal 56. Kopjes in hoofdletters, smallere kopbalk.
- Nieuwe logo's: scherpe SVG-merklogo's (simple-icons, LobeHub Icons) in plaats van de wazige Symbaloo-uitsneden met ingebakken tekst. Waar geen goed logo was (Glean, CE Toolkit, Venngage, Shortwave, Link, MemoMax) een gekleurde lettertegel; egym2garmin gebruikt het eigen app-icoon.
- Kortere namen in `links.json`: Antigravity, Glide, CE Toolkit, AI Docenten, MemoMax, egym2garmin, Garmin import, Afspraak.

## 1.4.0 – 2026-12-13

### Gewijzigd
- Rustiger tegels: een lichte tint van de gekozen kleur met donkere tekst (in donkere modus een donkere tint), in plaats van een volle kleur.
- Tegels maximaal 96 pixels (was 120), logo groter (60% van de tegel), tekst kleiner en dunner.
- De beschrijving verdwijnt pas onder 80 pixels (was 88).

### Toegevoegd
- Rechtsklik op een tegel (op een telefoon lang indrukken) opent het bewerkvenster: naam, link, beschrijving en logo wijzigen. Dit werkt ook in zoekresultaten en buiten Bewerken.

## 1.3.0 – 2026-12-13

### Opgelost
- Logo's: de meeste tegels toonden letters, omdat veel sites geen logo op de standaardplek hebben of het ophalen blokkeren. De logo's van alle 34 tegels staan nu als bestanden in `icons/` (uit de Symbaloo-webmix), en de pagina laadt ze zonder verzoeken naar andere sites.
- Automatisch ophalen (voor nieuwe tegels): bij sites op `*.github.io/<project>` wordt eerst in de projectmap gezocht. Een mislukte poging wordt na een dag opnieuw geprobeerd in plaats van na 7 dagen. Eerder onthouden resultaten worden eenmalig vergeten.

### Toegevoegd
- Korte beschrijving per tegel (`desc` in `links.json`), zichtbaar op de tegel als die groot genoeg is, anders in de tooltip. Zoeken doorzoekt ook de beschrijving. Alle 34 tegels hebben de beschrijving uit het handover-bestand.
- `icon` mag ook verwijzen naar een bestand in `icons/`.

## 1.2.0 – 2026-12-13

### Gewijzigd
- Geen tabbladen meer: alle groepen staan op één pagina, met een kopje per groep. Kleine groepen staan naast elkaar.
- Tegels passen zich in grootte aan, van 120 tot 48 pixels, zodat alles zo veel mogelijk op één scherm past.
- Een groep verplaats je met ▲ en ▼ bij het kopje (in Bewerken). Slepen naar een andere groep kan rechtstreeks.
- Letters op tegels slaan leestekens over ("Vergader-App (MemoMax)" wordt VM in plaats van V().

### Toegevoegd
- Logo per tegel, rechtstreeks van de site (`/apple-touch-icon.png`, daarna `/favicon.ico`), met letters als terugval. Geen externe logodienst.
- Optioneel eigen logo-adres per tegel (`icon` in `links.json`).

## 1.1.0 – 2026-12-13

### Gewijzigd
- `links.json`: voorbeeldtegels vervangen door 34 eigen AI-links (uit de Symbaloo-webmix "AI", zonder account-ID's), verdeeld over 7 thema's.
- Nieuwe openbare repo `Tuguntke/signpost` voor GitHub Pages; README en de standaard-repo in de pagina verwijzen daarnaar.

### Opgelost
- Bij het eerste bezoek (of als het open thema niet meer bestaat) werkte een thema-adres als `#bouwen-en-code` niet, omdat het thema werd gekozen vóór `links.json` was geladen.

## 1.0.0 – 2026-12-13

### Toegevoegd
- Startpagina met thema's als tabbladen en gekleurde tegels per thema.
- Zoeken in alle tegels (`/` om te zoeken, Enter opent het eerste resultaat).
- Bewerkmodus: tegels en thema's toevoegen, wijzigen, verwijderen, kleur kiezen, slepen (ook naar een ander thema), ongedaan maken.
- Synchroniseren via `links.json` in de repo, met melding bij lokale wijzigingen en bij een nieuwere versie op GitHub.
- Back-up als tekst (kopiëren en terugzetten).
- PWA: installeerbaar, werkt offline met de laatst bewaarde versie.

### Eerdere ontwikkeling
- Eerste versie als artifact op claude.ai, met synchronisatie via het Claude-account. Deze versie is daarvan afgeleid, maar heeft geen login nodig.
