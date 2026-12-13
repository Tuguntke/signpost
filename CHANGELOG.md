# Wijzigingen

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
