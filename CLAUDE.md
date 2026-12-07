# MotoLean site

Сайт приложения MotoLean: Corner Coach, GitHub Pages из `main`: https://muilton.github.io/motolean-site/. Пиши по-русски; коммиты на английском.

Один сайт, две части с одной и той же информацией:

| Часть | Для кого | Файлы |
|---|---|---|
| Основной сайт | люди | `index.html`, переводы `i18n/<code>.js` (12 языков + английский в самой странице), `img/`, `fonts/` |
| Часть для агентов | ИИ-ассистенты и поисковые агенты (Claude, ChatGPT, Gemini, Perplexity) | `llms.txt`, `llms-full.txt`, `agents/index.html`, JSON-LD в `index.html` между `<!-- agents:jsonld:start -->` и `<!-- agents:jsonld:end -->`, `robots.txt`, `sitemap.xml` |

## Правило синхронизации

**Если меняется информация в одной части, в том же PR она меняется и в другой.** Функции, бесплатное и Pro, цены и способы оплаты, языки, версия iOS, ограничения, точность, ссылки должны совпадать в основном сайте (на всех 13 языках) и в части для агентов. PR, который меняет только одну часть, неполный.

- Факты для агентов правятся в `llms-full.txt` (источник правды для этой части) и, если меняется суть, в `llms.txt`. После этого `python3 tools/build_agents.py` пересобирает `agents/index.html` и JSON-LD на главной; руками их не править. Версия приложения, предложения и список функций для JSON-LD лежат в словаре `app` в этом скрипте.
- Таблица «Free and Pro» (`#free-pro`, ключи `fp*`) повторяет `ProComparison.rows` в приложении (`MotoLean/ProComparisonView.swift`); при изменении Pro править приложение, таблицу на сайте и разделы Features / Price в `llms-full.txt`.
- Писать только проверенное: код приложения и `docs/app-guide.md` в репозитории MotoLean, страница App Store. Планы (режим джимханы, Ultimate) не выдавать за готовые функции.
- При каждом релизе: версия в `app` (`softwareVersion`), примечание о версии в разделе Price `llms-full.txt`, даты «last checked» в `llms-full.txt` и `lastmod` в `sitemap.xml`.
- Новая видимая строка на основном сайте — ключ `data-i18n` и перевод во всех 12 файлах `i18n/`.

## Git

Ветка → pull request → слияние в `main` → ветку сразу удалить (на GitHub и локально). Прямых пушей в `main` нет.
