# MotoLean site

Сайт приложения MotoLean: Corner Coach: https://muilton.github.io/motolean-site/ (GitHub Pages из `main`, корень репозитория; своего домена пока нет). Владелец пишет по-русски: отвечать и писать документы по-русски, сообщения коммитов по-английски.

Один проект, две части с одной и той же информацией:

| Часть | Для кого | Файлы |
|---|---|---|
| Сайт для людей | райдеры, 13 языков | `index.html`, `i18n/<код>.js`, `img/`, `fonts/` |
| Подсайт для агентов | ИИ-ассистенты (Claude, ChatGPT, Gemini, Perplexity) и поисковые агенты | `llms.txt`, `llms-full.txt`, `agents/index.html`, `robots.txt`, `sitemap.xml`, `tools/build_agents.py` |

## Главное правило: обе части всегда одинаковые

Любое изменение фактов о приложении в одной части в той же ветке и в том же pull request вносится и во вторую. Нельзя сливать PR, в котором поменялась только одна часть. Факты — это функции, Free и Pro, цены и пробный период, версия в App Store, языки, ограничения и точность, приватность, ссылки.

- Поменялся сайт для людей (`index.html` и все 12 словарей в `i18n/`) → поправить `llms-full.txt`, при смене ключевых фактов `llms.txt`, затем `python3 tools/build_agents.py`.
- Поменялся `llms-full.txt` или `llms.txt` → поправить `index.html` и все 12 словарей в `i18n/`.
- `agents/index.html` и блок JSON-LD в `index.html` (между `<!-- agents-jsonld -->`) руками не править: их пишет `tools/build_agents.py` из `llms-full.txt`. Версия (`softwareVersion`), список функций и тарифы в JSON-LD — в самом скрипте.
- После изменений обновить «Last checked» в `llms-full.txt`, «last checked» в скрипте и `lastmod` в `sitemap.xml`.
- Таблица Free и Pro (`#free-pro`, ключи `fp*`) повторяет `ProComparison.rows` из приложения (`MotoLean/ProComparisonView.swift`); список в `llms-full.txt` («Features») — те же строки. Меняется Pro → меняются все три.
- Писать только проверенное по коду приложения (`Muilton/MotoLean`, `docs/app-guide.md`), странице App Store и этому сайту. Планы не выдавать за готовые функции.

Перед PR проверить, что обе части говорят одно и то же: прочитать изменённые места в `index.html` и в `llms-full.txt` рядом.

## Git

Ветка → pull request → слияние в `main` (`gh pr merge --merge --delete-branch`) → удалить ветку локально. В `main` напрямую не коммитить и не пушить. Git и GitHub — через `git` и `gh` в терминале.

## Прочее

- Статистика посещений: Umami Cloud (скрипт в `<head>` `index.html`). На подсайте для агентов статистики нет, страница без скриптов.
- Переходы из ответов ИИ-ассистентов (ChatGPT, Perplexity, Claude, Gemini, Copilot и др.) Umami считает отдельным событием `ai-referral` (свойство `source`); список ассистентов — в скрипте перед Umami в `index.html`. Самих краулеров (GPTBot, ClaudeBot…) Umami не видит: они не выполняют JS, а логов запросов GitHub Pages не даёт. Для этого нужен свой домен за Cloudflare (AI Crawl Control).
- IndexNow: файл-ключ `<32 hex>.txt` в корне репозитория (не удалять и не переименовывать), `tools/indexnow.py` отправляет все URL из `sitemap.xml`; запускается workflow `.github/workflows/indexnow.yml` после каждой публикации Pages.
- `robots.txt` и `llms.txt` по стандарту ищут в корне домена (`muilton.github.io/robots.txt`), а не в папке проекта. Пока своего домена нет, агенты находят их по ссылкам: `<link rel="alternate">` в `index.html`, ссылка «For AI assistants» в подвале сайта, `sitemap.xml`.
