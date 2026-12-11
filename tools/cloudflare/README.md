# Аналитика сайта: люди и ИИ-агенты

Сайт motolean.app — статический (GitHub Pages), поэтому визиты считаются в двух местах.

| Кто | Чем считается | Где смотреть |
|---|---|---|
| Люди | скрипт Umami в `<head>` `index.html` (без cookies): просмотры, источники, страны, устройства, языки; события «App Store», «Section view», «Outbound link» и т. д. | Umami Cloud → motolean.app |
| Люди, пришедшие из ответа ИИ (ChatGPT, Perplexity, Claude, Gemini, Copilot…) | то же + событие **From AI assistant** (`source`, `via` = referrer/utm) | Umami → Events → From AI assistant |
| ИИ-краулеры, ИИ-поиск, ассистенты, поисковики | Cloudflare Worker `motolean-ai-visits` (этот каталог) шлёт в Umami событие по User-Agent | Umami → Events: **AI assistant**, **AI search**, **AI training**, **Search engine**; свойства `bot`, `operator`, `path`, `status`, `country` |
| То же, глазами Cloudflare | AI Crawl Control (бесплатно, по User-Agent; во вкладке Metrics на бесплатном тарифе только 24 часа) | Cloudflare → motolean.app → AI Crawl Control |

Боты JavaScript не выполняют, поэтому без серверного слоя Umami их не видит. Скрипт Umami сам отбрасывает ботов.

На бесплатном Umami Cloud можно только один сайт, поэтому события ботов идут в тот же сайт, но с хостом **bots.motolean.app**. Как смотреть:
- только люди: Umami → Filter → Hostname = `motolean.app` (удобно сохранить как сегмент «Люди»);
- только боты: Events, или Filter → Hostname = `bots.motolean.app`; бот, путь и страна — во вкладке Properties у событий.

Worker отправляет события с User-Agent обычного Chrome (Umami отбрасывает запросы с «ботовым» User-Agent), поэтому в столбцах «Браузер/Устройство/Город» у этих событий Chrome, Desktop и город дата-центра Cloudflare; настоящие данные — в свойствах `bot`, `operator`, `path`, `status`, `country`. Адрес приёма Umami Cloud — `https://gateway.umami.is/api/send` (тот же, что у скрипта на сайте).

Что значат группы:
- **AI assistant** — страницу открыли прямо сейчас, потому что человек спросил ассистента (ChatGPT-User, Claude-User, Perplexity-User…). Самый ценный сигнал: о MotoLean спрашивают.
- **AI search** — индексация для ответов ИИ-поиска (OAI-SearchBot, Claude-SearchBot, PerplexityBot).
- **AI training** — сбор для обучения моделей (GPTBot, ClaudeBot, CCBot, Meta…).
- **Search engine** — Googlebot, Bingbot, Applebot и др. Они же кормят Google AI Overviews / Gemini и Copilot: `Google-Extended` и `Applebot-Extended` — только токены в `robots.txt`, отдельного User-Agent у них нет.

Считаются только страницы и файлы для агентов (`/`, `*.html`, `*.txt`, `*.xml`, пути без расширения), а не картинки и шрифты.

## Настройки Cloudflare (зона motolean.app)

- DNS: записи `motolean.app` (A/AAAA на GitHub Pages) и `www` (CNAME) — **Proxied** (оранжевое облако). Без прокси Worker и AI Crawl Control ничего не видят.
- SSL/TLS → режим **Full** (не Flexible: будет бесконечный редирект; не Full (strict): если GitHub не продлит свой сертификат за прокси, сайт не упадёт).
- Security → Bots: **Bot Fight Mode выключен**, **Block AI bots — Do not block**, **AI Labyrinth выключен**, **Manage robots.txt (Content Signals) выключен** — сайт хочет, чтобы ИИ его читали, а `robots.txt` у нас свой.
- Workers Routes: `motolean.app/*` и `www.motolean.app/*` → `motolean-ai-visits`, режим отказа **Fail open** (если кончится бесплатный лимит 100 000 запросов в день, сайт откроется без Worker).

Сертификат GitHub Pages: GitHub продлевает его через Let's Encrypt; за прокси Cloudflare продление иногда не проходит. Посетители этого не заметят (у них сертификат Cloudflare, а режим Full принимает и просроченный сертификат GitHub). Если в настройках Pages появится ошибка домена — временно поставить облако серым, дождаться сертификата, вернуть оранжевое.

## Обновить Worker

Cloudflare → Workers & Pages → motolean-ai-visits → Edit code → вставить `ai-visits-worker.js` → Deploy. Новый бот — строка в `BOTS`.

## Не считать свои визиты

Открыть сайт один раз с `?notrack` в каждом своём браузере (`?track` включает обратно).
