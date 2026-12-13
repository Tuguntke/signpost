# Mijn startpagina

Een persoonlijke startpagina met tegels per thema, vergelijkbaar met Symbaloo, maar zonder reclame, zonder account en zonder trackers. Het is één HTML-bestand en draait op GitHub Pages.

- **Live pagina**: `https://tuguntke.github.io/startpagina/` (werkt pas als GitHub Pages aanstaat, zie hieronder)
- **Repo (broncode)**: `https://github.com/Tuguntke/startpagina`. Dit is níet de pagina zelf.

## Wat het doet

1. Bovenaan staan tabbladen per thema (bijvoorbeeld *AI-assistenten*, *Bouwen & code*).
2. Elk thema heeft gekleurde tegels. Een klik opent de site in een nieuw tabblad.
3. Het zoekveld zoekt in de tegels van alle thema's. Met `/` spring je naar het zoekveld, Enter opent het eerste resultaat.
4. Onder **Bewerken** voeg je tegels en thema's toe, wijzig je ze of verwijder je ze. Je kiest een kleur, sleept tegels in een andere volgorde of naar een ander thema, en kunt een verwijdering ongedaan maken.

## Waar je tegels staan

- Het bestand **`links.json`** in deze repo is de gedeelde versie. Elk apparaat dat de pagina opent, laadt dit bestand.
- Een wijziging die je in de pagina maakt, staat eerst **alleen op dat apparaat** (in de browser, `localStorage`). Onderaan zie je dan *Je wijzigingen staan alleen op dit apparaat*.
- Om een wijziging op al je apparaten te krijgen: kies **Op al je apparaten zetten** → **Kopiëren** → open `links.json` op GitHub (potloodje, ingelogd) → selecteer alles, plak en kies **Commit changes**. Na een paar minuten is de nieuwe versie overal te zien.
- Je kunt `links.json` ook rechtstreeks op GitHub bewerken. Apparaten zonder eigen lokale wijzigingen nemen de nieuwe versie vanzelf over.
- Heeft een apparaat eigen wijzigingen terwijl `links.json` intussen is veranderd, dan meldt de pagina dat. Je kiest dan zelf: jouw versie op GitHub zetten, of **Gebruik versie van GitHub**.
- **Back-up** (onder Bewerken) geeft al je tegels als tekst om te kopiëren of terug te zetten. Daarmee neem je ook tegels over uit de eerdere versie op claude.ai.

**Privacy**: de pagina zelf stuurt niets naar een server en laadt geen lettertypen of scripts van andere sites. Wel is `links.json` via GitHub Pages openbaar te lezen voor wie het adres kent, ook als de repo privé is. Zet er dus geen geheime links in (bijvoorbeeld links met een toegangscode).

## GitHub Pages aanzetten (eenmalig)

1. Ga naar `https://github.com/Tuguntke/startpagina` → **Settings** → **Pages**.
2. Kies bij *Build and deployment* → *Source*: **Deploy from a branch**, branch **main**, map **/ (root)** en klik op **Save**.
3. Na een à twee minuten staat de pagina op `https://tuguntke.github.io/startpagina/`.

GitHub Pages werkt bij een gratis GitHub-account alleen voor **openbare** repo's. De repo is privé aangemaakt. Heb je geen betaald abonnement (GitHub Pro), zet de repo dan eerst openbaar: **Settings** → **General** → helemaal onderaan **Change visibility** → **Make public**. Er staan geen geheimen in, alleen de code en `links.json`.

## Instellen als startpagina in Chrome

**Instellingen** → **Bij opstarten** → **Specifieke pagina of reeks pagina's openen** → **Een nieuwe pagina toevoegen** → `https://tuguntke.github.io/startpagina/`.
Een thema direct openen kan met het thema achter een `#`, bijvoorbeeld `…/startpagina/#ai-assistenten`.

## Op je telefoon installeren

- **Android (Chrome)**: open de pagina → menu (⋮) → **Toevoegen aan startscherm** of **App installeren**.
- **iPhone (Safari)**: open de pagina → deelknop → **Zet op beginscherm**.

## Beperkingen

- Op de tegels staan letters, geen logo's van de sites. Logo's ophalen zou verzoeken naar andere servers betekenen.
- Synchroniseren gaat via `links.json` op GitHub, dus met een paar handelingen en niet automatisch. Een automatische koppeling met bijvoorbeeld Google Drive vraagt een login en een eigen Google-sleutel.
- Na een commit duurt het een paar minuten voordat GitHub Pages de nieuwe `links.json` toont.

## Techniek

Eén `index.html` met inline CSS en JavaScript, zonder bouwstap of externe bibliotheken. Verder `manifest.json` en `sw.js` (PWA; netwerk eerst, offline de laatst bewaarde versie), `links.json` (de tegels) en iconen. Wijzigingen per versie staan in [CHANGELOG.md](CHANGELOG.md).
