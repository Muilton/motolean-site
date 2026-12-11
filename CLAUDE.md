# MotoLean site

Сайт приложения MotoLean: Corner Coach: https://motolean.app/ (GitHub Pages из `main`, корень репозитория; домен куплен в Cloudflare, файл `CNAME`, DNS-записи в режиме «DNS only»). Старый адрес muilton.github.io/motolean-site/ GitHub перенаправляет на домен. Владелец пишет по-русски: отвечать и писать документы по-русски, сообщения коммитов по-английски.

Один проект, две части с одной и той же информацией:

| Часть | Для кого | Файлы |
|---|---|---|
| Сайт для людей | райдеры, 13 языков | `index.html`, `i18n/<код>.js`, `img/`, `fonts/` |
| Подсайт для агентов | ИИ-ассистенты (Claude, ChatGPT, Gemini, Perplexity) и поисковые агенты | `llms.txt`, `llms-full.txt`, `agents/index.html`, `robots.txt`, `sitemap.xml`, `tools/build_agents.py` |

## Главное правило: обе части всегда одинаковые

Любое изменение фактов о приложении в одной части в той же ветке и в том же pull request вносится и во вторую. Нельзя сливать PR, в котором поменялась только одна часть. Факты — это функции, Free и Pro, цены и пробный период, версия в App Store, языки, ограничения и точность, приватность, ссылки.

- Поменялся сайт для людей (`index.html` и все 12 словарей в `i18n/`) → поправить `llms-full.txt`, при смене ключевых фактов `llms.txt`, затем `python3 tools/build_agents.py`.
- Поменялся `llms-full.txt` или `llms.txt` → поправить `index.html` и все 12 словарей в `i18n/`.
- `agents/index.html` и в `index.html` блоки между маркерами `agents-jsonld` (MobileApplication и FAQPage), `compare` (таблица сравнения), `faq` (видимый FAQ) и `updated` (строка «Updated» в подвале) руками не править: их пишет `tools/build_agents.py` из `llms-full.txt` (разделы «FAQ», «Compared with other lean angle apps», строка «Last checked»). Версия (`VERSION`), список функций и тарифы с ценами в JSON-LD — в самом скрипте. Переводы этих блоков — ключи `faqQ*`/`faqA*`/`cmp*` в `i18n/`; скрипт печатает, каких ключей не хватает в словарях. Меняется порядок или число вопросов в FAQ — переписать ключи во всех 12 словарях.
- В `sitemap.xml` только канонические адреса: главная без `?lang=`, `agents/`, llms-файлы. `<link rel="canonical">` главной указывает на корень; переводы подставляет скрипт, поэтому `?lang=` в sitemap и `hreflang` не возвращать, пока нет статических страниц `/ru/` и т. д.
- После изменений обновить «Last checked» в `llms-full.txt` (из неё скрипт берёт дату для `/agents/` и строки «Updated» на сайте) и `lastmod` в `sitemap.xml`, адреса в IndexNow после слияния отправит workflow `IndexNow`.
- Таблица Free и Pro (`#free-pro`, ключи `fp*`) повторяет `ProComparison.rows` из приложения (`MotoLean/ProComparisonView.swift`); список в `llms-full.txt` («Features») — те же строки. Меняется Pro → меняются все три.
- Писать только проверенное по коду приложения (`Muilton/MotoLean`, `docs/app-guide.md`), странице App Store и этому сайту. Планы не выдавать за готовые функции.

Перед PR проверить, что обе части говорят одно и то же: прочитать изменённые места в `index.html` и в `llms-full.txt` рядом.

## Git

Ветка → pull request → слияние в `main` (`gh pr merge --merge --delete-branch`) → удалить ветку локально. В `main` напрямую не коммитить и не пушить. Git и GitHub — через `git` и `gh` в терминале.

## Прочее

- Статистика посещений: Umami Cloud (скрипт в `<head>` `index.html`). На подсайте для агентов статистики нет, страница без скриптов.
- Переходы из ответов ИИ-ассистентов (ChatGPT, Perplexity, Claude, Gemini, Copilot и др.) Umami считает отдельным событием `ai-referral` (свойство `source`); список ассистентов — в скрипте перед Umami в `index.html`. Переходы из Google AI Mode так не отличить: referrer у них google.com. Самих краулеров (GPTBot, ClaudeBot…) Umami не видит: они не выполняют JS. Увидеть их можно только в логах перед сайтом: Cloudflare в режиме прокси (AI Crawl Control), сейчас DNS only.
- IndexNow: файл-ключ `2a6a9f891bc95a9edbe7001ca7a05c8e.txt` в корне (не удалять и не переименовывать). `tools/indexnow.py` отправляет все адреса motolean.app из `sitemap.xml`; его сам запускает workflow `.github/workflows/indexnow.yml` после каждой публикации Pages, руками — `python3 tools/indexnow.py`.
- `robots.txt`, `llms.txt` и `sitemap.xml` лежат в корне домена (`motolean.app/robots.txt`), где их ищут боты. Сайт поддержки и политика конфиденциальности остаются на `muilton.github.io/motolean-legal/`.
