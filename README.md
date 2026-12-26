# MotoLean site

Landing page for MotoLean: Lean Angle Coach, the lean angle meter and voice corner coach for iPhone.

Static HTML, served by GitHub Pages from `main`: https://motolean.app/. Sources of truth for the copy and the screenshots live in the app repository (`AppStore/site`).

## Languages

The page is written in English in `index.html`. The other 12 languages of the app (de, es, fr, it, ja, ko, pl, pt-BR, ru, tr, uk, zh-Hans) are dictionaries in `i18n/<code>.js`, keyed by the `data-i18n` attributes of the page; the voice tips, phase names and other terms are the ones the app uses (`Localizable.xcstrings`). The language comes from `?lang=<code>`, then the visitor's earlier choice, then the browser's languages; the menu in the header switches it. Screenshots exist in English and Russian only.

The "Free and Pro" table (`#free-pro`, keys `fp*`) lists the same rows as the app's Free and Pro screen (`ProComparison.rows` in `MotoLean/ProComparisonView.swift`), in the app's own wording; when Pro changes, change both.

## For AI assistants

The same facts about the app, for AI assistants and search agents: `llms.txt` (short map), `llms-full.txt` (full description, the source for the agent page), `agents/index.html` (plain HTML with schema.org `MobileApplication` and `FAQPage`), `robots.txt`, `sitemap.xml`. `python3 tools/build_agents.py` rebuilds `agents/index.html` and the JSON-LD block in `index.html` from `llms-full.txt`. The site and these files must always say the same thing: see `CLAUDE.md`.

Support: https://motolean.app/support/ (`support/`), privacy policy: https://motolean.app/privacy/ (`privacy/`).

Comparisons with other lean angle apps, in English: https://motolean.app/compare/ (`compare/`, shared style `compare/compare.css`). The same facts and tables are in the "Compared by name" section of `llms-full.txt`.

## Third-party assets

- Photos in `img/photo/` are from Unsplash under the [Unsplash License](https://unsplash.com/license): [Harlie Raethel](https://unsplash.com/photos/fjVnFfC1-BY), [Nick van der Wiel](https://unsplash.com/photos/4ldc6lB9oBw), [track photo](https://unsplash.com/photos/A-15Xn_QSwc).
- Fonts in `fonts/` (Inter for Latin and Cyrillic, Noto Sans Math for symbols) are under the SIL Open Font License 1.1, served from this repository. Japanese, Korean and Chinese use Noto Sans JP / KR / SC, picked by the page language; where they are not installed the system's CJK fonts are used.
