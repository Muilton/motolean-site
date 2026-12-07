# MotoLean site

Landing page for MotoLean: Corner Coach, the lean angle meter and voice corner coach for iPhone.

Static HTML, served by GitHub Pages from `main`. Sources of truth for the copy and the screenshots live in the app repository (`AppStore/site`).

## For AI assistants

The same facts for AI assistants and search agents: [`llms.txt`](llms.txt) and [`llms-full.txt`](llms-full.txt) ([llmstxt.org](https://llmstxt.org/)), a plain HTML page [`agents/`](agents/) with schema.org `MobileApplication` and `FAQPage` markup, the `MobileApplication` JSON-LD on the main page, `robots.txt` that welcomes AI crawlers, and `sitemap.xml`. `agents/index.html` and the JSON-LD are built from `llms-full.txt` by `python3 tools/build_agents.py`.

**Keep both parts the same:** when the information changes in one part (the page for people in 13 languages, or the part for agents), change the other in the same pull request. See `CLAUDE.md`.

Note: crawlers read `robots.txt` and `llms.txt` from the root of a domain, and this site lives in a folder of `muilton.github.io`. The root has no `robots.txt`, so all crawlers are allowed by default; agents find `llms.txt` through the links on the page and in `sitemap.xml`. A custom domain would make both files authoritative.

## Languages

The page is written in English in `index.html`. The other 12 languages of the app (de, es, fr, it, ja, ko, pl, pt-BR, ru, tr, uk, zh-Hans) are dictionaries in `i18n/<code>.js`, keyed by the `data-i18n` attributes of the page; the voice tips, phase names and other terms are the ones the app uses (`Localizable.xcstrings`). The language comes from `?lang=<code>`, then the visitor's earlier choice, then the browser's languages; the menu in the header switches it. Screenshots exist in English and Russian only.

The "Free and Pro" table (`#free-pro`, keys `fp*`) lists the same rows as the app's Free and Pro screen (`ProComparison.rows` in `MotoLean/ProComparisonView.swift`), in the app's own wording; when Pro changes, change both.

Support and privacy policy: https://muilton.github.io/motolean-legal/

## Third-party assets

- Photos in `img/photo/` are from Unsplash under the [Unsplash License](https://unsplash.com/license): [Harlie Raethel](https://unsplash.com/photos/fjVnFfC1-BY), [Nick van der Wiel](https://unsplash.com/photos/4ldc6lB9oBw), [track photo](https://unsplash.com/photos/A-15Xn_QSwc).
- Fonts in `fonts/` (Inter for Latin and Cyrillic, Noto Sans Math for symbols) are under the SIL Open Font License 1.1, served from this repository. Japanese, Korean and Chinese use Noto Sans JP / KR / SC, picked by the page language; where they are not installed the system's CJK fonts are used.
