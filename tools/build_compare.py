#!/usr/bin/env python3
"""Builds the translated comparison articles from the English ones.

The English pages in compare/ are the source and are edited by hand. Their text is cut into segments (the inner HTML of
title, h1-h3, p, li, th, td and blockquote, the header and footer links, the meta description, breadcrumb names and
aria-labels); tools/compare_i18n/<code>.json maps each English segment to its translation. The script writes
<dir>/compare/<slug>/index.html for every language (dir: de, es, fr, it, ja, ko, pl, pt-br, ru, tr, uk, zh-hans),
and in all 13 versions, the English ones included, the hreflang links (between the hreflang markers) and the language
row under the breadcrumbs (between the langs markers). Segments without a translation stay in English and are listed,
so after an edit of an English page: run the script, add the listed segments to all 12 dictionaries, run it again.

    python3 tools/build_compare.py
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://motolean.app"
SLUGS = ["", "lean-angle-apps-compared", "motolean-vs-apex", "motolean-vs-truelean", "lean-angle-app-prices",
         "lean-angle-meter-vs-corner-coach"]
# (code for lang/hreflang, folder, name of the language in itself)
LANGS = [("en", "", "English"), ("de", "de", "Deutsch"), ("es", "es", "Español"), ("fr", "fr", "Français"),
         ("it", "it", "Italiano"), ("ja", "ja", "日本語"), ("ko", "ko", "한국어"), ("pl", "pl", "Polski"),
         ("pt-BR", "pt-br", "Português (Brasil)"), ("ru", "ru", "Русский"), ("tr", "tr", "Türkçe"),
         ("uk", "uk", "Українська"), ("zh-Hans", "zh-hans", "简体中文")]

BLOCK = re.compile(r'<(title|h1|h2|h3|p|li|th|td|blockquote)((?: [^>]*)?)>(.*?)</\1>', re.S)
HREFLANG = re.compile(r'\n?<!-- hreflang -->.*?<!-- /hreflang -->', re.S)
LANGROW = re.compile(r'\n?<!-- langs -->.*?<!-- /langs -->', re.S)


def path(folder, slug):
    return "/" + (folder + "/" if folder else "") + "compare/" + (slug + "/" if slug else "")


def translator(code):
    if code == "en":
        return lambda s: s, set()
    try:
        with open(os.path.join(ROOT, "tools", "compare_i18n", code + ".json"), encoding="utf-8") as f:
            d = json.load(f)
    except FileNotFoundError:
        d = {}
    missing = set()

    def t(s):
        key = s.strip()
        if not re.search(r'[A-Za-z]', re.sub(r'<[^>]+>', '', key)):
            return s
        if key in d:
            return d[key]
        missing.add(key)
        return s
    return t, missing


def translate(doc, code, folder, t):
    doc = BLOCK.sub(lambda m: f'<{m.group(1)}{m.group(2)}>{t(m.group(3).strip())}</{m.group(1)}>', doc)
    doc = re.sub(r'<header>.*?</header>|<footer>.*?</footer>',
                 lambda r: re.sub(r'(<a [^>]*>)([^<]+)(</a>)', lambda m: m.group(1) + t(m.group(2)) + m.group(3), r.group(0)),
                 doc, flags=re.S)
    doc = re.sub(r'(<meta (?:name="description"|property="og:description"|property="og:title") content=")([^"]*)(")',
                 lambda m: m.group(1) + html.escape(t(html.unescape(m.group(2)))) + m.group(3), doc)
    doc = re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{html.escape(t(html.unescape(m.group(1))))}"', doc)

    def ld(m):
        data = json.loads(m.group(2))
        for item in data:
            if item.get("@type") == "Article":
                item["headline"] = t(item["headline"])
                item["description"] = t(item["description"])
                item["inLanguage"] = code
            for el in item.get("itemListElement", []):
                el["name"] = t(el["name"])
        return m.group(1) + json.dumps(data, ensure_ascii=False, indent=1) + "\n" + m.group(3)
    doc = re.sub(r'(<script type="application/ld\+json">\n)(.*?)\n(</script>)', ld, doc, flags=re.S)
    doc = doc.replace('<html lang="en">', f'<html lang="{code}">')
    doc = doc.replace(f'{SITE}/compare/', f'{SITE}/{folder}/compare/')
    doc = doc.replace('href="/compare/', f'href="/{folder}/compare/')
    doc = doc.replace(f'href="/{folder}/compare/compare.css"', 'href="/compare/compare.css"')
    doc = doc.replace('href="/"', f'href="/?lang={code}"').replace('href="/#', f'href="/?lang={code}#')
    return doc


def blocks(doc, slug, code, t):
    links = [f'<link rel="alternate" hreflang="{c}" href="{SITE}{path(f, slug)}">' for c, f, _ in LANGS]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{path("", slug)}">')
    doc = re.sub(r'(<link rel="canonical"[^>]*>)',
                 lambda m: m.group(1) + "\n<!-- hreflang -->\n" + "\n".join(links) + "\n<!-- /hreflang -->", doc, count=1)
    row = "".join(
        f'<a href="{path(f, slug)}" lang="{c}" hreflang="{c}"' + (' aria-current="true"' if c == code else '') + f'>{n}</a>'
        for c, f, n in LANGS)
    nav = f'\n<!-- langs --><nav class="langs" aria-label="{html.escape(t("Language"))}">{row}</nav><!-- /langs -->'
    return re.sub(r'(<p class="crumbs">.*?</p>)', lambda m: m.group(1) + nav, doc, count=1, flags=re.S)


def main():
    report = {}
    for slug in SLUGS:
        src = os.path.join(ROOT, "compare", slug, "index.html")
        with open(src, encoding="utf-8") as f:
            en = LANGROW.sub("", HREFLANG.sub("", f.read()))
        for code, folder, _ in LANGS:
            t, missing = translator(code)
            doc = en if code == "en" else translate(en, code, folder, t)
            doc = blocks(doc, slug, code, t)
            out = os.path.join(ROOT, folder, "compare", slug, "index.html")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "w", encoding="utf-8") as f:
                f.write(doc)
            report.setdefault(code, set()).update(missing)
    bad = {c: m for c, m in report.items() if m}
    for c, m in bad.items():
        print(f"{c}: {len(m)} segments not translated")
        for s in sorted(m):
            print("   ", s[:110])
    print("Built", len(SLUGS) * len(LANGS), "pages.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
