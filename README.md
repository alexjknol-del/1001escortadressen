# 1001escortadressen.nl

Statische site, geen framework. `build.py` genereert de map `dist/` met alleen de standaardbibliotheek
van Python. De gegenereerde bestanden staan niet in de repository; Cloudflare Pages draait de build.

## Lokaal bouwen

```
python3 build.py
python3 check.py dist
```

`check.py` controleert kapotte interne links, dummytekst, em-dashes, aanspreekvormen in de tweede
persoon, externe links zonder nofollow, dubbele titles en descriptions, en de aanwezigheid van
sitemap, robots, 404 en favicon. Beide sites komen daar schoon doorheen.

## Cloudflare Pages

- Framework preset: None
- Build command: `python3 build.py`
- Build output directory: `dist`
- Production branch: `main`

## Inhoud

45 pagina's, Nederlands met een Engelse versie onder `/en/`. Acht voorbeeldprofielen, als voorbeeld
gemarkeerd op de kaart, in de paginatitel en in een blok bovenaan elke profielpagina. Er staan geen
bestaande personen op de site en er is niets te boeken. Alle externe verwijzingen zijn branded en
staan op nofollow.
