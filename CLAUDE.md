# MotoLean site

Сайт приложения MotoLean: Corner Coach: https://motolean.app/ (GitHub Pages из `main`, корень репозитория; домен куплен в Cloudflare, файл `CNAME`, DNS-записи в режиме Proxied: ответы идут через Cloudflare, `server: cloudflare`, проверено 12 декабря 2026; это указано в политике конфиденциальности). Старый адрес muilton.github.io/motolean-site/ GitHub перенаправляет на домен. Владелец пишет по-русски: отвечать и писать документы по-русски, сообщения коммитов по-английски.

Один проект, две части с одной и той же информацией:

| Часть | Для кого | Файлы |
|---|---|---|
| Сайт для людей | райдеры, 13 языков | `index.html`, `i18n/<код>.js`, `img/`, `fonts/`; поддержка `support/`, политика конфиденциальности `privacy/` и статьи сравнения с конкурентами `compare/` (английский оригинал) и их переводы `<язык>/compare/` на 12 языков |
| Подсайт для агентов | ИИ-ассистенты (Claude, ChatGPT, Gemini, Perplexity) и поисковые агенты | `llms.txt`, `llms-full.txt`, `agents/index.html`, `robots.txt`, `sitemap.xml`, `tools/build_agents.py` |

## Главное правило: обе части всегда одинаковые

Любое изменение фактов о приложении в одной части в той же ветке и в том же pull request вносится и во вторую. Нельзя сливать PR, в котором поменялась только одна часть. Факты — это функции, Free и Pro, цены и пробный период, версия в App Store, языки, ограничения и точность, приватность, ссылки.

- Поменялся сайт для людей (`index.html` и все 12 словарей в `i18n/`) → поправить `llms-full.txt`, при смене ключевых фактов `llms.txt`, затем `python3 tools/build_agents.py`.
- Поменялся `llms-full.txt` или `llms.txt` → поправить `index.html` и все 12 словарей в `i18n/`.
- `agents/index.html` и в `index.html` блоки между маркерами `agents-jsonld` (MobileApplication и FAQPage), `compare` (таблица сравнения), `faq` (видимый FAQ) и `updated` (строка «Updated» в подвале) руками не править: их пишет `tools/build_agents.py` из `llms-full.txt` (разделы «FAQ», «Compared with other lean angle apps», строка «Last checked»). Версия (`VERSION`), список функций и тарифы с ценами в JSON-LD — в самом скрипте. Переводы этих блоков — ключи `faqQ*`/`faqA*`/`cmp*` в `i18n/`; скрипт печатает, каких ключей не хватает в словарях. Меняется порядок или число вопросов в FAQ — переписать ключи во всех 12 словарях.
- В `sitemap.xml` только канонические адреса: главная без `?lang=`, `support/`, `privacy/`, `compare/` и её статьи вместе с переводами (`de/compare/…`, `pt-br/compare/…`, `zh-hans/compare/…`), `agents/`, llms-файлы. `<link rel="canonical">` главной указывает на корень; переводы подставляет скрипт, поэтому `?lang=` в sitemap и `hreflang` не возвращать, пока нет статических страниц `/ru/` и т. д.
- После изменений обновить «Last checked» в `llms-full.txt` (из неё скрипт берёт дату для `/agents/` и строки «Updated» на сайте) и `lastmod` в `sitemap.xml`, адреса в IndexNow после слияния отправит workflow `IndexNow`.
- Таблица Free и Pro (`#free-pro`, ключи `fp*`) повторяет `ProComparison.rows` из приложения (`MotoLean/ProComparisonView.swift`); список в `llms-full.txt` («Features») — те же строки. Меняется Pro → меняются все три.
- Писать только проверенное по коду приложения (`Muilton/MotoLean`, `docs/app-guide.md`), странице App Store и этому сайту. Планы не выдавать за готовые функции.

- Переводы статей сравнения: папки `de/ es/ fr/ it/ ja/ ko/ pl/ pt-br/ ru/ tr/ uk/ zh-hans/` с `compare/` внутри. Руками не править: их пишет `python3 tools/build_compare.py` из английских страниц `compare/` и словарей `tools/compare_i18n/<код>.json` (английский фрагмент → перевод). Он же вставляет во все 78 страниц `hreflang` (между маркерами `hreflang`) и строку выбора языка под хлебными крошками (маркеры `langs`). Поменялась английская статья → запустить скрипт, он перечислит непереведённые фрагменты (они остаются по-английски) → добавить их во все 12 словарей → запустить снова. В переводах статей сравнения приложение везде называется полностью «MotoLean: Corner Coach» (решение владельца 14 декабря 2026), без локальных имён из App Store; цены остаются в долларах США. Ссылки «Comparisons» на главной ведут на статьи на языке посетителя (`a[data-compare]` в `index.html`).
- Статьи сравнения `compare/` (обзор, «10 приложений по 21 параметру», vs Apex, vs TrueLean, цены, «креномер или тренер»; общий стиль `compare/compare.css`) и раздел «Compared by name» в `llms-full.txt` — одни и те же факты и таблицы. Меняется цена, версия или функция конкурента (или наша) → правятся обе части, дата проверки («checked on …») в обоих местах. Данные о конкурентах — только со страниц App Store (`Muilton/motolean-competitors`, витрина США); чего на странице нет — «Not stated», не догадки. В каждой статье честный блок «где другие сильнее». JSON-LD статей (Article + BreadcrumbList) в самих страницах.

## Имя приложения и даты обновления

- Приложение везде называть полным именем из App Store: «MotoLean: Corner Coach» — в title, заголовках, og-тегах, schema.org (`name`; короткое «MotoLean» только в `alternateName`), в llms-файлах и в текстах, где речь о приложении. В переводах главной — локализованное имя из App Store (в статьях сравнения `<язык>/compare/` — всегда «MotoLean: Corner Coach») (`fastlane/metadata/<язык>/name.txt` в `Muilton/MotoLean`: «MotoLean: тренер поворотов», «MotoLean : coach de virages» и т. д.). Исключения: подписка «MotoLean Pro», чужое приложение «MotoLean X», папка «MotoLean» в приложении «Файлы», адреса.
- У каждой страницы и каждого llms-файла есть дата последнего обновления информации, видимая и в разметке: видимая строка («Updated …», «Last updated …», «last checked …», в `<time datetime>`) и `dateModified` в JSON-LD (WebPage, Article или MobileApplication). Поменялся текст страницы → в том же PR обновить обе даты и `lastmod` в `sitemap.xml`. Для главной, `/agents/` и `llms.txt` дату пишет `tools/build_agents.py` из «Last checked» в `llms-full.txt`.

Перед PR проверить, что обе части говорят одно и то же: прочитать изменённые места в `index.html` и в `llms-full.txt` рядом.

## Git

Ветка → pull request → слияние в `main` (`gh pr merge --merge --delete-branch`) → ветку сразу удалить и на GitHub, и локально, без отдельного вопроса владельцу: согласие на слияние уже означает согласие на удаление ветки. В `main` напрямую не коммитить и не пушить. Git и GitHub — через `git` и `gh` в терминале.

## Прочее

- Без горизонтальной прокрутки (решение владельца 15 декабря 2026). Ни на одной странице, на главной точно, нет блоков, которые надо листать вбок или которые обрезаны по краю: на телефоне (проверять 375–440 px, все 13 языков) таблицы перестраиваются в строки или карточки (`.cmp` на главной, `compare/compare.js` + `compare.css` на страницах сравнения), графики помещаются по ширине, скриншоты идут столбиком, примеры поворотов листаются только стрелками и свайпом по одной целой карточке. Мелкие подписи капсом — с line-height не меньше 1.3, чтобы перенос не налезал.
- Статистика посещений: Umami Cloud (скрипт в `<head>` `index.html`). На подсайте для агентов статистики нет, страница без скриптов.
- IndexNow: файл-ключ `2a6a9f891bc95a9edbe7001ca7a05c8e.txt` в корне (не удалять и не переименовывать). `tools/indexnow.py` отправляет все адреса motolean.app из `sitemap.xml`; его сам запускает workflow `.github/workflows/indexnow.yml` после каждой публикации Pages, руками — `python3 tools/indexnow.py`.
- Яндекс Вебмастер: права на сайт подтверждены файлом `yandex_abf256281bbbc882.html` в корне (не удалять и не переименовывать). Google Search Console подтверждён через DNS, Bing Webmaster добавлен.
- `robots.txt`, `llms.txt` и `sitemap.xml` лежат в корне домена (`motolean.app/robots.txt`), где их ищут боты. Поддержка (`motolean.app/support/`) и политика конфиденциальности (`motolean.app/privacy/`) — часть этого сайта; их адреса стоят в приложении (`AppLinks` в `SupportView.swift`) и в App Store Connect. Старые адреса `muilton.github.io/motolean-legal/` перенаправляют сюда. Меняется политика или ответы поддержки → разделы «Support» и «Privacy» в `llms-full.txt` в том же PR.
