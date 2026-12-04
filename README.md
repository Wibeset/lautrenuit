# Travailler sur le site de L’autre nuit

Du HTML statique, une feuille de style et un petit script, publiés par GitHub Pages sur `lautrenuit.app` (`CNAME`).
La structure et le design reprennent ceux de Coutume (`../coutume`) : fond encre `#0a0a0b` sous un grain léger,
titres en Headland One (`assets/fonts/`), texte en Helvetica, liens marqués par leur soulignement. L’accent est la
lavande de l’app (`#b9a6ff`, l’onglet Nuits en sombre), et le halo derrière le téléphone reprend `NightHalo` : indigo,
violet et lavande. L’accueil est coupé en deux : le texte à gauche, un grand iPhone fixe à droite dont l’écran suit la
section lue (`assets/main.js`).

## Pages

| English | Français | Español |
| --- | --- | --- |
| `/` | `/fr/` | `/es/` |
| `/support/` | `/fr/assistance/` | `/es/soporte/` |
| `/privacy/` | `/fr/confidentialite/` | `/es/privacidad/` |
| `/how-to-remember-your-dreams/` | `/fr/se-souvenir-de-ses-reves/` | `/es/como-recordar-los-suenos/` |
| `/dream-journal-app/` | `/fr/journal-de-reves/` | `/es/diario-de-suenos/` |
| `/lucid-dreaming-reality-checks/` | `/fr/reve-lucide-tests-de-realite/` | `/es/sueno-lucido-pruebas-de-realidad/` |

L’anglais est la langue par défaut (`x-default`) ; chaque page déclare ses équivalents (`hreflang`). Le français et
l’espagnol sont tutoyés, comme l’app. L’autre nuit est « une app » : on l’accorde au féminin. Les liens sont relatifs ;
seule `404.html` garde des liens depuis la racine.

## Au quotidien

- **Pages** : tous les textes sont dans `scripts/site/content.py` ; `python3 scripts/site/build.py .` refait toutes les
  pages, `404.html`, `sitemap.xml` et `llms.txt`. Ne pas retoucher le HTML généré. Ne décrire que ce que l’app fait
  (`../lautrenuit-ios/README.md`) : elle n’interprète jamais les rêves et ne donne aucun conseil de santé.
- **Styles** : modifier `assets/style.css`, puis `scripts/build-css.sh` pour produire `style.min.css`.
- **Captures de l’app** : `scripts/capture-screens.sh fr` (ou `en`, `es`) compile `../lautrenuit-ios`, la lance dans
  le simulateur avec les rêves d’exemple et capture les cinq écrans (Nuits, capture, un rêve, un élément, Ciel), en
  sombre, en AVIF et WebP, dans `assets/screens/<langue>/`. `SKIP_BUILD=1` réutilise le dernier build.
- **Icône et images** : le logo est dessiné une seule fois, par `../lautrenuit-ios/Scripts/make-app-icon.swift`.
  `python3 scripts/make-images.py` en tire l’icône du site, les favicons et les images Open Graph (trois langues).
  Il faut Google Chrome.
- **Prévisualiser** : `python3 -m http.server` à la racine, puis http://localhost:8000.
- **Publier** : un push sur `main` déploie avec `.github/workflows/pages.yml`.

## Avant le lancement

- **Domaine** : faire pointer `lautrenuit.app` sur GitHub Pages.
- **App Store** : à la sortie, transformer la pastille « Bientôt sur l’App Store » (`<span class="store">`) en lien
  vers l’App Store, ajouter `apple-itunes-app` et `installUrl` dans le JSON-LD, et changer la phrase « arrive bientôt »
  de `L10N` et des questions fréquentes.
- **Pubs** : ajouter L’autre nuit à la liste « Tu aimeras aussi » de Coutume, Reliure, Arpente, Porcom et Dernier Verre.
