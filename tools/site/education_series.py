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
DESCRIPTION='Olimpiade internaționale, PISA, profesori, reforma educației, universități și studii avansate: analize, date și propuneri pentru viitorul educației românești.'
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
    return f'''<section class="wrap education-dossier-teaser" aria-labelledby="olympiad-series-title">
<div class="education-dossier-panel">
<div class="education-dossier-intro"><p class="eyebrow">DOSAR TEMATIC · {len(articles)} ARTICOLE</p>
<h2 id="olympiad-series-title"><a href="{PATH}">Școala<br/> românească</a></h2>
<p>De la medaliile olimpicilor și rezultatele PISA la universități și cariere. Ce ne spune educația despre viitorul României?</p>
<div class="education-dossier-actions"><a class="education-dossier-cta" href="{PATH}">Citește dosarul complet <span aria-hidden="true">→</span></a>
<a class="education-dossier-share" href="{FB}" target="_blank" rel="noopener noreferrer">Distribuie pe Facebook</a></div></div>
<a class="education-dossier-photo" href="{PATH}" aria-label="Citește dosarul Școala românească"><picture><source media="(max-width: 760px)" srcset="/assets/img/dosar-scoala-clasa-mobil.webp"/><img src="/assets/img/dosar-scoala-clasa.webp" alt="Imagine ilustrativă generată cu AI: o sală de clasă, bănci, cărți și un caiet de matematică." width="1200" height="800" loading="lazy" decoding="async"/></picture><span class="education-dossier-photo-credit">Imagine ilustrativă · AI</span></a>
</div></section>'''

def hub_main():
    articles=items()
    return f'''<main id="main"><section class="wrap education-hub-intro">
<a class="education-hub-back" href="/">← Acasă</a><p class="eyebrow">DOSAR TEMATIC · EDUCAȚIE</p>
<h1>{TITLE}</h1><p class="lead">{DESCRIPTION}</p>
<p class="education-hub-context">De la performanța olimpicilor înainte și după 1989 la educația de bază, rolul profesorului, noile paradigme de învățare și evoluția universităților. Dosarul va fi completat pe măsură ce publicăm noi analize.</p>
<p class="education-hub-context"><strong>Constatarea de ansamblu:</strong> excelența olimpică nu garantează competențe de bază pentru întreaga generație; calitatea predării, echitatea și capacitatea universităților contează împreună. Prioritatea este învățarea de bază, iar digitalizarea și cercetarea sunt direcții complementare. Datele nu demonstrează singure cauzalitatea.</p><p class="education-hub-context"><strong>Actualizare · 2 ianuarie 2027:</strong> Titularizarea din 2027 nu este blocată de suspendarea generală a angajărilor, dar disponibilitatea posturilor, metodologia, calendarul și cheltuielile aprobate rămân condiții aplicabile. <a href="/proiecte/profesorul-si-scoala-romaneasca-1969-2026#actualizare-titularizare-2027">Cronologia și sursele</a>.</p><p class="education-hub-context"><strong>Metodologie:</strong> Sursele primare, anii și populațiile analizate sunt indicate în fiecare parte. ChatGPT, Claude și Gemini au fost utilizate ca instrumente de documentare și verificare editorială, nu ca surse statistice sau juridice. <a href="/contact">Corecții și contribuții</a>.</p><div class="education-hub-share"><a class="btn" href="{FB}" target="_blank" rel="noopener noreferrer">Distribuie dosarul pe Facebook</a><p>{len(articles)} articole publicate · se actualizează</p></div>
</section><section class="wrap olympiad-series education-hub-series" aria-labelledby="education-articles"><div class="education-hub-section-heading"><h2 id="education-articles">Articolele dosarului</h2><p>În ordinea publicării</p></div><h3>Învățământul preuniversitar · părțile I–V</h3><div class="olympiad-series-grid">{''.join(card(a) for a in articles[:5])}</div><h3>Învățământul superior și cercetarea</h3><div class="olympiad-series-grid">{''.join(card(a) for a in articles[5:])}</div></section></main>'''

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
    # Regenerate English overview and restore matching language links.
    from editorial_refresh import translate_pages, update_home_and_directory, navigation
    translate_pages()
    update_home_and_directory()
    navigation()

