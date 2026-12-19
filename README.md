# Atlas des projets TotalEnergies

Site personnel et non officiel de Massimo Feltrin : 58 projets de TotalEnergies expliqués à partir de deux documents publics, le Document d’enregistrement universel 2025 et le rapport Sustainability & Climate 2026.

**Voir le site : [massfr.github.io/atlas-totalenergies](https://massfr.github.io/atlas-totalenergies/)**

Site statique sans framework : carte du monde interactive, fiches projet avec carte de localisation, page de chiffres, version française et anglaise, thème clair et sombre.

Chaque page a sa propre adresse, pré-rendue en HTML pour les moteurs de recherche : `/projets/tyra/` en français, `/en/projects/tyra/` en anglais. Les anciennes adresses en `#tyra` redirigent vers la bonne page.

## Contenu du dépôt

| Dossier | Rôle |
|---|---|
| `src/` | Code de l’application : `core.js` (routes, fiches, cartes, recherche, SEO), `homeA.js` (accueil), `scenes.js` (illustrations), `style.css` et `A.css` (styles) |
| `data/source.html` | Données des 58 projets, textes FR/EN et fond de carte |
| `data/pdata.js` | Copie des données projets, utilisée par le build pour le contenu sans JavaScript |
| `build.py` | Assemble `src/` et `data/` dans `docs/assets/app.js` et `app.css`, puis lance le pré-rendu |
| `prerender.py` | Écrit une page HTML par adresse (124 pages FR/EN), `404.html`, `sitemap.xml`, `robots.txt` et `og-image.jpg` |
| `docs/` | Le site publié sur GitHub Pages |
| `tests/` | Vérifications Playwright : affichage sur 11 tailles d’écran, contrastes, SEO |

## Construire le site

```bash
python3 build.py          # écrit docs/ (assets, 124 pages, sitemap)
```

Le build a besoin de Python 3, de Node.js et de Playwright (Chromium) pour le pré-rendu.

## Lancer les vérifications

```bash
pip install playwright && playwright install chromium
python3 tests/full.py     # affichage, contrastes, erreurs JavaScript
python3 tests/seo.py      # HTML statique, canonical, hreflang, sitemap, 404, titres, descriptions, liens
```

## Sources

Tous les chiffres viennent du DEU 2025 (publié le 27 mars 2026) et du rapport Sustainability & Climate 2026 de TotalEnergies, avec la page citée sur chaque fiche. Seules les coordonnées GPS des sites ont été ajoutées pour placer les projets sur la carte ; les positions sont approximatives.

Ce site n’est ni édité ni validé par TotalEnergies.
