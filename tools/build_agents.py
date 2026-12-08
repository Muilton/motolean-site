"""Builds the pages for AI assistants from llms-full.txt (the source of truth).

Run from the repository root: python3 tools/build_agents.py
- agents/index.html: the same facts as plain HTML with schema.org MobileApplication + FAQPage (JSON-LD);
- index.html (the site for people): the same MobileApplication JSON-LD between the agents-jsonld markers.
"""
import json, re, html
full = open('llms-full.txt').read()
faq = re.findall(r'\*\*(.+?)\*\*\n(.+?)(?:\n\n|\Z)', full.split('## FAQ',1)[1], flags=re.S)
faq = [(q.strip(), a.strip()) for q,a in faq]
SITE = "https://muilton.github.io/motolean-site/"
BASE = SITE + "agents/"
STORE = "https://apps.apple.com/app/id6834775947"
features = ["Live lean angle with maximum left and right","Peak lean angle and side spoken after each corner in a Bluetooth headset","Over-lean alert","Background recording with the screen locked and auto-pause","Ride history with smoothed route map, lean and speed charts","Handlebar calibration and a garage of bikes","GPX and CSV export, iCloud Drive backup","Siri, Action button and Shortcuts","MotoLean Pro: corner score from 0 to 100","MotoLean Pro: spoken verdict and one tip after each corner","MotoLean Pro: four-phase corner breakdown (braking, tip-in, apex, exit)","MotoLean Pro: repeated corners compared pass by pass, Analytics, rider profile","MotoLean Pro: CSV for video telemetry overlays"]
app = {
 "@context":"https://schema.org","@type":"MobileApplication","@id":SITE+"#app",
 "name":"MotoLean: Corner Coach","alternateName":"MotoLean",
 "description":"iPhone app for motorcyclists that measures lean angle and coaches cornering technique by voice: the peak lean after every corner and, with MotoLean Pro, a score out of 100 and one tip for the next corner.",
 "operatingSystem":"iOS 17.0 or later","applicationCategory":"SportsApplication","applicationSubCategory":"Motorcycle riding, lean angle and cornering coach",
 "softwareVersion":"1.2","contentRating":"4+","isAccessibleForFree":True,
 "downloadUrl":STORE,"installUrl":STORE,"url":SITE,
 "sameAs":[STORE],
 "image":SITE+"img/icon.jpg",
 "inLanguage":["en","de","es","fr","it","ja","ko","pl","pt-BR","ru","tr","uk","zh-Hans"],
 "featureList":features,
 "offers":[{"@type":"Offer","name":"Free download","price":"0","priceCurrency":"USD","url":STORE},
           {"@type":"Offer","name":"MotoLean Pro (monthly, yearly or lifetime in-app purchase; price set in the App Store)","url":STORE}],
 "author":{"@type":"Person","name":"Ihar Pus"},
 "publisher":{"@type":"Person","name":"Ihar Pus"},
 "audience":{"@type":"Audience","audienceType":"Motorcycle riders learning to lean and improve cornering technique"}
}
faqld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}
def md_inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'(https://[^\s<)]+)', r'<a href="\1">\1</a>', s)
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
<title>MotoLean: Corner Coach — lean angle and voice cornering coach for iPhone (facts for AI assistants)</title>
<meta name="description" content="MotoLean: Corner Coach is an iPhone app for motorcyclists: live lean angle, the peak lean spoken after every corner, and with MotoLean Pro a score out of 100 and one tip for the next corner. Features, Free vs Pro, limits and FAQ.">
<link rel="canonical" href="{BASE}">
<link rel="alternate" type="text/markdown" title="llms.txt" href="{SITE}llms.txt">
<link rel="alternate" type="text/plain" title="Full description (llms-full.txt)" href="{SITE}llms-full.txt">
<meta property="og:title" content="MotoLean: Corner Coach — facts for AI assistants">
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
a{{color:#0a58ca}} .lead{{font-size:1.15rem}} .cta{{display:inline-block;background:#16181d;color:#fff;padding:.6rem 1.1rem;border-radius:.6rem;text-decoration:none;font-weight:600}}
nav ul{{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:.4rem 1rem}} small{{color:#5b6170}}
@media (prefers-color-scheme:dark){{body{{background:#111317;color:#e8eaee}} a{{color:#7fb0ff}} .cta{{background:#e8eaee;color:#111317}} h2{{border-color:#2a2e36}} small{{color:#9aa1ad}}}}
</style>
</head>
<body>
<header>
<p><small>Facts about the app for AI assistants and search agents · Machine-readable: <a href="../llms.txt">llms.txt</a> · <a href="../llms-full.txt">llms-full.txt</a> · For people: <a href="../">the MotoLean website</a> (13 languages)</small></p>
<h1>MotoLean: Corner Coach</h1>
<p class="lead">An iPhone app for motorcyclists that measures lean angle and coaches cornering technique by voice. After every corner it speaks your peak lean angle in your helmet and, with MotoLean Pro, a score out of 100 and one tip for the next corner.</p>
<p><a class="cta" href="{STORE}">Download on the App Store</a></p>
<p><small>Free to download · iPhone, iOS 17 or later · 13 languages · no account, no ads · last checked 8 December 2026</small></p>
<nav aria-label="Contents"><ul>
<li><a href="#who-it-is-for">Who it is for</a></li><li><a href="#features">Features</a></li><li><a href="#price">Price</a></li><li><a href="#limits">Limits</a></li><li><a href="#faq">FAQ</a></li><li><a href="#links">Official links</a></li></ul></nav>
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
<li><a href="{STORE}">App Store: MotoLean: Corner Coach</a></li>
<li><a href="../">Official website</a>: how the corner model works, validation, Free and Pro</li>
<li><a href="https://muilton.github.io/motolean-legal/">Support and FAQ</a></li>
<li><a href="https://muilton.github.io/motolean-legal/privacy.html">Privacy policy</a></li>
</ul>
</section>
</main>
<footer><p><small>Mount the phone securely and keep your eyes on the road. MotoLean is not a safety device.</small></p></footer>
</body>
</html>
'''
open('agents/index.html','w').write(page)

# The site for people carries the same MobileApplication description.
main = open('index.html').read()
block = ('<!-- agents-jsonld: built by tools/build_agents.py from llms-full.txt, do not edit by hand -->\n'
         '<script type="application/ld+json">\n' + json.dumps(app, ensure_ascii=False, indent=1) + '\n</script>\n'
         '<!-- /agents-jsonld -->')
main, n = re.subn(r'<!-- agents-jsonld:.*?<!-- /agents-jsonld -->', lambda m: block, main, flags=re.S)
if n != 1:
    raise SystemExit('index.html: agents-jsonld markers not found')
open('index.html', 'w').write(main)
print(len(faq), 'faq')
