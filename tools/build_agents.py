"""Builds the pages for AI assistants from llms-full.txt (the source of truth).

Run from the repository root: python3 tools/build_agents.py
- agents/index.html: the same facts as plain HTML with schema.org MobileApplication + FAQPage (JSON-LD);
- index.html (the site for people): the same MobileApplication JSON-LD and the FAQPage between the agents-jsonld
  markers, the visible comparison table and FAQ (English, with i18n keys cmp*/faqQ*/faqA*) between the compare and faq
  markers, and the "Updated" line in the footer. Translations of those keys live in i18n/<code>.js and are checked here.
- llms.txt: the "Last updated" line under the summary, the same date as "Last checked" in llms-full.txt.
"""
import json, re, html, glob, datetime
VERSION = "1.3"   # App Store version; also shown on the site as "Updated: <date> · version <VERSION>"
full = open('llms-full.txt').read()
checked = re.search(r'^Last checked [^:]+: (\d{1,2} \w+ \d{4})\.', full, flags=re.M).group(1)
checked_iso = datetime.datetime.strptime(checked, '%d %B %Y').date().isoformat()
cmp_md = re.search(r'## Compared with other lean angle apps\n.*?\n(\|.*?)\n\n', full, flags=re.S).group(1).split('\n')
cmp_rows = [[c.strip() for c in l.strip('|').split('|')] for l in cmp_md if not l.startswith('|---')]
faq = re.findall(r'\*\*(.+?)\*\*\n(.+?)(?:\n\n|\Z)', full.split('## FAQ',1)[1], flags=re.S)
faq = [(q.strip(), a.strip()) for q,a in faq]
SITE = "https://motolean.app/"
BASE = SITE + "agents/"
STORE = "https://apps.apple.com/app/id6834775947"
features = ["Live lean angle with maximum left and right","Peak lean angle and side spoken after each corner in a Bluetooth headset","Over-lean alert","Background recording with the screen locked and auto-pause","Ride history with smoothed route map, lean and speed charts","Handlebar calibration and a garage of bikes","GPX and CSV export, iCloud Drive backup","Siri, Action button and Shortcuts","MotoLean Pro: corner score from 0 to 100","MotoLean Pro: spoken verdict and one tip after each corner","MotoLean Pro: four-phase corner breakdown (braking, tip-in, apex, exit)","MotoLean Pro: repeated corners compared pass by pass, Analytics, rider profile","MotoLean Pro: CSV for video telemetry overlays"]
app = {
 "@context":"https://schema.org","@type":"MobileApplication","@id":SITE+"#app",
 "name":"MotoLean: Lean Angle Coach","alternateName":["MotoLean","MotoLean: Corner Coach"],
 "description":"iPhone app for motorcyclists that measures lean angle and coaches cornering technique by voice: the peak lean after every corner and, with MotoLean Pro, a score out of 100 and one tip for the next corner.",
 "operatingSystem":"iOS 17.0 or later","applicationCategory":"SportsApplication","applicationSubCategory":"Motorcycle riding, lean angle and cornering coach",
 "softwareVersion":VERSION,"dateModified":checked_iso,"contentRating":"4+","isAccessibleForFree":True,
 "downloadUrl":STORE,"installUrl":STORE,"url":SITE,
 "sameAs":[STORE],
 "image":SITE+"img/icon.jpg",
 "screenshot":[SITE+"img/app/en/"+n+".jpg" for n in ("corner","ride","analytics","dash","cornermap","profile","share")],
 "inLanguage":["en","de","es","fr","it","ja","ko","pl","pt-BR","ru","tr","uk","zh-Hans"],
 "featureList":features,
 "offers":[{"@type":"Offer","name":"Free download","price":"0","priceCurrency":"USD","url":STORE},
           {"@type":"Offer","name":"MotoLean Pro monthly (in-app subscription, US price)","price":"4.99","priceCurrency":"USD","url":STORE},
           {"@type":"Offer","name":"MotoLean Pro yearly (in-app subscription, US price)","price":"29.99","priceCurrency":"USD","url":STORE},
           {"@type":"Offer","name":"MotoLean Pro lifetime (one-time in-app purchase, US price)","price":"69.99","priceCurrency":"USD","url":STORE}],
 "softwareHelp":{"@type":"WebPage","name":"Support and FAQ","url":SITE+"support/"},
 "author":{"@type":"Person","name":"Ihar Pus"},
 "publisher":{"@type":"Person","name":"Ihar Pus"},
 "audience":{"@type":"Audience","audienceType":"Motorcycle riders learning to lean and improve cornering technique"}
}
faqld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
def md_inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'(https://[^\s<)]+)', r'<a href="\1">\1</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)  # bold = the better value in a comparison row
    return s
# Body: convert llms-full sections (after the intro) to HTML
body = full.split('## In one paragraph',1)[1].split('## FAQ',1)[0]
body = '## In one paragraph' + body
out=[]; inlist=None
for line in body.split('\n'):
    if line.startswith('### '):
        if inlist: out.append(f'</{inlist}>'); inlist=None
        out.append(f'<h3>{md_inline(line[4:])}</h3>')
    elif line.startswith('## '):
        if inlist: out.append(f'</{inlist}>'); inlist=None
        if out: out.append('</section>')
        t=line[3:]; sid=re.sub(r'[^a-z]+','-',t.split(' (')[0].lower()).strip('-')
        out.append(f'<section id="{sid}">\n<h2>{md_inline(t)}</h2>')
    elif line.startswith('|'):
        if line.startswith('|---'): continue
        cells = [md_inline(c.strip()) for c in line.strip('|').split('|')]
        if inlist != 'table':
            if inlist: out.append(f'</{inlist}>')
            out.append('<table>'); inlist = 'table'
            heads = [html.escape(re.sub(r'<[^>]+>', '', c), quote=True) for c in cells]
            out.append('<tr>' + ''.join(f'<th scope="col">{c}</th>' for c in cells) + '</tr>'); continue
        # data-label: on a phone each row becomes a card of "column: value" lines, without sideways scrolling
        out.append(f'<tr><th scope="row">{cells[0]}</th>' + ''.join(f'<td data-label="{heads[i + 1] if i + 1 < len(heads) else ""}">{c}</td>' for i, c in enumerate(cells[1:])) + '</tr>')
    elif re.match(r'^(- |\d+\. )', line):
        kind = 'ol' if line[0].isdigit() else 'ul'
        if inlist!=kind:
            if inlist: out.append(f'</{inlist}>')
            out.append(f'<{kind}>'); inlist=kind
        out.append('<li>'+md_inline(re.sub(r'^(- |\d+\. )','',line))+'</li>')
    elif line.strip():
        if inlist: out.append(f'</{inlist}>'); inlist=None
        out.append('<p>'+md_inline(line)+'</p>')
if inlist: out.append(f'</{inlist}>')
out.append('</section>')
faqhtml = '\n'.join(f'<h3>{html.escape(q)}</h3>\n<p>{md_inline(a)}</p>' for q,a in faq)
page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MotoLean: Lean Angle Coach — lean angle and voice cornering coach for iPhone (facts for AI assistants)</title>
<meta name="description" content="MotoLean: Lean Angle Coach is an iPhone app for motorcyclists: live lean angle, the peak lean spoken after every corner, and with MotoLean Pro a score out of 100 and one tip for the next corner. Features, Free vs Pro, limits and FAQ.">
<link rel="canonical" href="{BASE}">
<link rel="alternate" type="text/markdown" title="llms.txt" href="{SITE}llms.txt">
<link rel="alternate" type="text/plain" title="Full description (llms-full.txt)" href="{SITE}llms-full.txt">
<meta property="og:title" content="MotoLean: Lean Angle Coach — facts for AI assistants">
<meta property="og:description" content="Lean angle meter and voice corner coach for motorcyclists, on iPhone.">
<meta property="og:url" content="{BASE}">
<meta property="og:type" content="website">
<meta name="apple-itunes-app" content="app-id=6834775947">
<script type="application/ld+json">
{json.dumps(app, ensure_ascii=False, indent=1)}
</script>
<script type="application/ld+json">
{json.dumps(faqld, ensure_ascii=False, indent=1)}
</script>
<style>
body{{font:17px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif;max-width:46rem;margin:0 auto;padding:1.5rem 1.2rem 4rem;color:#16181d;background:#fff}}
h1{{font-size:1.9rem;line-height:1.2;margin:.5rem 0}} h2{{margin-top:2.4rem;border-top:1px solid #e3e5ea;padding-top:1.2rem}} h3{{margin-top:1.4rem}}
a{{color:#0a58ca;overflow-wrap:anywhere}} .lead{{font-size:1.15rem}} .cta{{display:inline-block;background:#16181d;color:#fff;padding:.6rem 1.1rem;border-radius:.6rem;text-decoration:none;font-weight:600}}
table{{border-collapse:collapse;width:100%}} th,td{{text-align:left;vertical-align:top;padding:.45rem .6rem .45rem 0;border-top:1px solid #e3e5ea}}
nav ul{{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:.4rem 1rem}} small{{color:#5b6170}}
@media (max-width:700px){{table,tbody,tr,th,td{{display:block}} tr:first-child{{display:none}} tr{{border-top:1px solid #e3e5ea;padding:.6rem 0}} th,td{{border:0;padding:.15rem 0}} td{{display:grid;grid-template-columns:40% 1fr;gap:.6rem}} td::before{{content:attr(data-label);color:#5b6170}}}}
@media (prefers-color-scheme:dark){{body{{background:#111317;color:#e8eaee}} a{{color:#7fb0ff}} .cta{{background:#e8eaee;color:#111317}} h2{{border-color:#2a2e36}} small{{color:#9aa1ad}} tr,th,td{{border-color:#2a2e36}} td::before{{color:#9aa1ad}}}}
</style>
</head>
<body>
<header>
<p><small>Facts about the app for AI assistants and search agents · Machine-readable: <a href="../llms.txt">llms.txt</a> · <a href="../llms-full.txt">llms-full.txt</a> · For people: <a href="../">the MotoLean: Lean Angle Coach website</a> (13 languages)</small></p>
<h1>MotoLean: Lean Angle Coach</h1>
<p class="lead">An iPhone app for motorcyclists that measures lean angle and coaches cornering technique by voice. After every corner it speaks your peak lean angle in your helmet and, with MotoLean Pro, a score out of 100 and one tip for the next corner.</p>
<p><a class="cta" href="{STORE}">Download on the App Store</a></p>
<p><small>Free to download · iPhone, iOS 17 or later · 13 languages · no account, no ads · version {VERSION} · last checked {checked} · formerly MotoLean: Corner Coach</small></p>
<nav aria-label="Contents"><ul>
<li><a href="#who-it-is-for">Who it is for</a></li><li><a href="#features">Features</a></li><li><a href="#free-vs-pro">Free vs Pro</a></li><li><a href="#price">Price</a></li><li><a href="#compared-with-other-lean-angle-apps">Compared</a></li><li><a href="#compared-by-name">Compared by name</a></li><li><a href="#limits">Limits</a></li><li><a href="#privacy">Privacy</a></li><li><a href="#faq">FAQ</a></li><li><a href="#links">Official links</a></li></ul></nav>
</header>
<main>
{chr(10).join(out)}
<section id="faq">
<h2>FAQ</h2>
{faqhtml}
</section>
<section id="links">
<h2>Official links</h2>
<ul>
<li><a href="{STORE}">App Store: MotoLean: Lean Angle Coach</a></li>
<li><a href="../">Official website</a>: how the corner model works, validation, Free and Pro</li>
<li><a href="https://motolean.app/accuracy/">Accuracy: how the lean angle is measured and checked</a></li>
<li><a href="https://motolean.app/compare/">Comparisons with other apps</a>: <a href="https://motolean.app/compare/lean-angle-apps-compared/">10 apps on 21 points</a>, <a href="https://motolean.app/compare/motolean-vs-apex/">vs Apex</a>, <a href="https://motolean.app/compare/motolean-vs-truelean/">vs TrueLean</a>, <a href="https://motolean.app/compare/lean-angle-app-prices/">prices</a>, <a href="https://motolean.app/compare/lean-angle-meter-vs-corner-coach/">meter or coach</a>; also in <a href="https://motolean.app/de/compare/">Deutsch</a>, <a href="https://motolean.app/es/compare/">Español</a>, <a href="https://motolean.app/fr/compare/">Français</a>, <a href="https://motolean.app/it/compare/">Italiano</a>, <a href="https://motolean.app/ja/compare/">日本語</a>, <a href="https://motolean.app/ko/compare/">한국어</a>, <a href="https://motolean.app/pl/compare/">Polski</a>, <a href="https://motolean.app/pt-br/compare/">Português</a>, <a href="https://motolean.app/ru/compare/">Русский</a>, <a href="https://motolean.app/tr/compare/">Türkçe</a>, <a href="https://motolean.app/uk/compare/">Українська</a>, <a href="https://motolean.app/zh-hans/compare/">简体中文</a></li>
<li><a href="https://motolean.app/support/">Support and FAQ</a></li>
<li><a href="https://motolean.app/privacy/">Privacy policy</a></li>
</ul>
</section>
</main>
<footer><p><small>Mount the phone securely and keep your eyes on the road. MotoLean: Lean Angle Coach is not a safety device.</small></p></footer>
</body>
</html>
'''
open('agents/index.html','w').write(page)

# The site for people carries the same MobileApplication description.
main = open('index.html').read()
def put(main, name, inner):
    block = f'<!-- {name}: built by tools/build_agents.py from llms-full.txt, do not edit by hand -->\n{inner}\n<!-- /{name} -->'
    main, n = re.subn(rf'<!-- {name}:.*?<!-- /{name} -->', lambda m: block, main, flags=re.S)
    if n != 1:
        raise SystemExit(f'index.html: {name} markers not found')
    return main
main = put(main, 'agents-jsonld',
    '<script type="application/ld+json">\n' + json.dumps(app, ensure_ascii=False, indent=1) + '\n</script>\n'
    '<script type="application/ld+json">\n' + json.dumps(faqld, ensure_ascii=False, indent=1) + '\n</script>')
e = lambda t: html.escape(t, quote=False)
head, rows = cmp_rows[0], cmp_rows[1:]
t = ['<table class="cmp">', f'<thead><tr><td></td><th scope="col" class="ml">{e(head[1])}</th><th scope="col" data-i18n="cmpH">{e(head[2])}</th></tr></thead>', '<tbody>']
keys = ['cmpH', 'cmpLabel', 'cmpTitle', 'cmpLead', 'faqLabel', 'faqTitle', 'updated', 'version']
for i, (r, m, o) in enumerate(rows, 1):
    t.append(f'<tr><th scope="row" data-i18n="cmpR{i}">{e(r)}</th><td class="ml" data-i18n="cmpM{i}">{e(m)}</td><td class="ot" data-i18n="cmpO{i}">{e(o)}</td></tr>')
    keys += [f'cmpR{i}', f'cmpM{i}', f'cmpO{i}']
t += ['</tbody>', '</table>']
main = put(main, 'compare', '\n'.join(t))
def a_html(a):  # answers on the page: links only, no bare URLs
    return re.sub(r'(https://[^\s<)]+)', r'<a href="\1">\1</a>', e(a))
fq = []
for i, (q, a) in enumerate(faq, 1):
    fq += [f'<h3 data-i18n="faqQ{i}">{e(q)}</h3>', f'<p data-i18n-html="faqA{i}">{a_html(a)}</p>']
    keys += [f'faqQ{i}', f'faqA{i}']
main = put(main, 'faq', '\n'.join(fq))
main = put(main, 'updated', f'<p class="updated"><span data-i18n="updated">Updated:</span> <time data-date datetime="{checked_iso}">{checked}</time> · <span data-i18n="version">version</span> {VERSION}</p>')
open('index.html', 'w').write(main)

# llms.txt carries the same date as llms-full.txt, so an agent reading only the short file knows how fresh it is.
short = open('llms.txt').read()
line = f'Last updated: {checked} (checked against the app, its App Store page and this website).'
if re.search(r'^Last updated: .*$', short, flags=re.M):
    short = re.sub(r'^Last updated: .*$', line, short, count=1, flags=re.M)
else:
    short = re.sub(r'^(> .*\n)', lambda m: m.group(1) + '\n' + line + '\n', short, count=1, flags=re.M)
open('llms.txt', 'w').write(short)

# Every language must translate the generated blocks; a missing key would show English on that language's page.
for f in sorted(glob.glob('i18n/*.js')):
    src = open(f).read()
    miss = [k for k in keys if not re.search(rf'\b{k}:', src)]
    if miss:
        print(f'{f}: missing {", ".join(miss)}')
print(len(faq), 'faq')
