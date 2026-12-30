"""Dosarul Școala românească. Add future articles to data/educatie.json, then
run python tools/site/education_series.py to refresh the dossier and home.
navigation.py's homepage generator also reads the same registry."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json,re

ROOT=Path(__file__).resolve().parents[2]
DOMAIN='https://proiectromania.ro'
PATH='/dosar/scoala-romaneasca'
URL=DOMAIN+PATH
TITLE='Dosarul Școala românească'
DESCRIPTION='Olimpiade internaționale, PISA, cariera profesorilor și reforma educației: analize, date și propuneri pentru viitorul școlii românești.'
IMAGE=DOMAIN+'/assets/img/dosar-scoala-romaneasca.png'
FB='https://www.facebook.com/sharer/sharer.php?u='+quote(URL,safe='')
DATA=ROOT/'data/educatie.json'

def items():
    return json.loads(DATA.read_text())

def card(i):
    p=escape(i['path'],quote=True)
    return (f'<article class="olympiad-series-card">{i["cover_html"]}'
            f'<div class="olympiad-series-content"><p class="olympiad-series-meta">{escape(i["part"])}</p>'
            f'<h3><a href="{p}">{escape(i["title"])}</a></h3>'
            f'<p class="olympiad-series-summary">{escape(i["summary"])}</p>'
            f'<a class="home-text-link olympiad-series-link" href="{p}">{escape(i["link_label"])}</a></div></article>')

def home_section():
    articles=items()
    recent=''.join(f'<li><a href="{escape(a["path"],quote=True)}">{escape(a["title"])} <span aria-hidden="true">→</span></a></li>' for a in articles[-2:])
    return f'''<section class="wrap education-dossier-teaser" aria-labelledby="olympiad-series-title">
<div class="education-dossier-panel">
<div class="education-dossier-intro"><p class="eyebrow">DOSAR TEMATIC · EDUCAȚIE</p><h2 id="olympiad-series-title"><a href="{PATH}">Școala românească</a></h2>
<p>{DESCRIPTION}</p><div class="education-dossier-actions"><a class="btn" href="{PATH}">Deschide dosarul · {len(articles)} articole <span aria-hidden="true">→</span></a><a class="home-text-link" href="{FB}" target="_blank" rel="noopener noreferrer">Distribuie pe Facebook</a></div></div>
<div class="education-dossier-recent"><h3>Articole recente</h3><ul>{recent}</ul></div>
</div></section>'''

def hub_main():
    articles=items()
    return f'''<main id="main"><section class="wrap education-hub-intro">
<a class="education-hub-back" href="/">← Acasă</a><p class="eyebrow">DOSAR TEMATIC · EDUCAȚIE</p>
<h1>{TITLE}</h1><p class="lead">{DESCRIPTION}</p>
<p class="education-hub-context">De la performanța olimpicilor înainte și după 1989 la educația de bază, rolul profesorului și noile paradigme de învățare. Dosarul va fi completat pe măsură ce publicăm noi analize, inclusiv despre universități.</p>
<div class="education-hub-share"><a class="btn" href="{FB}" target="_blank" rel="noopener noreferrer">Distribuie dosarul pe Facebook</a><p>{len(articles)} articole publicate · se actualizează</p></div>
</section><section class="wrap olympiad-series education-hub-series" aria-labelledby="education-articles"><div class="education-hub-section-heading"><h2 id="education-articles">Articolele dosarului</h2><p>În ordinea publicării</p></div><div class="olympiad-series-grid">{''.join(card(a) for a in articles)}</div></section></main>'''

def schema():
    return {"@context":"https://schema.org","@type":"CollectionPage","name":TITLE,"description":DESCRIPTION,"url":URL,"inLanguage":"ro","image":IMAGE,"isPartOf":{"@type":"WebSite","name":"Proiect România","url":DOMAIN+"/"},"mainEntity":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":n,"url":DOMAIN+a["path"],"name":a["title"]} for n,a in enumerate(items(),1)]}}

def update_home(source):
    pattern=r'<section class="wrap (?:olympiad-series|education-dossier-teaser)" aria-labelledby="olympiad-series-title">.*?</section>'
    text,n=re.subn(pattern,lambda _:home_section(),source,count=1,flags=re.S)
    if n!=1:raise ValueError("Education dossier section not found")
    return text

def render_hub(template):
    head,rest=template.split('</head>',1)
    head=re.sub(r'<title>.*?</title>',f'<title>{TITLE} | Proiect România</title>',head,flags=re.S)
    head=re.sub(r'<meta content="[^"]*" name="description"/>',f'<meta content="{escape(DESCRIPTION,quote=True)}" name="description"/>',head)
    head=re.sub(r'<link href="[^"]*" rel="canonical"/>',f'<link href="{URL}" rel="canonical"/>',head)
    head=re.sub(r'<link[^>]+hreflang="[^"]+"[^>]*/>','',head)
    for prop,val in [('og:title',TITLE),('og:description',DESCRIPTION),('og:url',URL),('og:type','website'),('og:image',IMAGE)]:
        head,n=re.subn(r'<meta content="[^"]*" property="'+prop+r'"/>',f'<meta content="{escape(val,quote=True)}" property="{prop}"/>',head)
        if n!=1:raise ValueError("OG tag missing: "+prop)
    if 'og:image:alt' not in head: head+='<meta property="og:image:alt" content="Dosarul Școala românească — Proiect România"/>'
    if 'og:locale' not in head: head+='<meta property="og:locale" content="ro_RO"/>'
    head=re.sub(r'<script type="application/ld\+json">.*?</script>',lambda _: '<script type="application/ld+json">'+json.dumps(schema(),ensure_ascii=False)+'</script>',head,flags=re.S)
    head=re.sub(r'/assets/homepage\.css\?v=[^"]+', '/assets/homepage.css?v=20261230-dosar',head)
    rest=re.sub(r'<main[\s\S]*?</main>',lambda _:hub_main(),rest,count=1)
    # Hub is Romanian only; do not present the homepage as a translated version.
    rest=re.sub(r'<div class="languages"[^>]*>.*?</div>','',rest,flags=re.S)
    rest=re.sub(r'<script defer="" src="/assets/site\.js\?rev=[^"]*"></script>','<script defer="" src="/assets/site.js?rev=20261230-dosar"></script>',rest)
    return head+'</head>'+rest

if __name__=='__main__':
    homepage=ROOT/'index.html'
    source=homepage.read_text()
    hub=ROOT/'dosar/scoala-romaneasca.html';hub.parent.mkdir(parents=True,exist_ok=True)
    hub.write_text(render_hub(source))
    homepage.write_text(update_home(source))
