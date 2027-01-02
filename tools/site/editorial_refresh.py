"""Bilingual editorial navigation and the December 2026 verified project updates.
Run after navigation.py (also usable independently). Keep original detailed RO reports."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json,re

ROOT=Path(__file__).resolve().parents[2]
DOMAIN='https://proiectromania.ro'
G='/initiative-cetatenesti/gradina-comunitara-icoanei-ioanid'
F='/initiative-cetatenesti/facem-loc-urbanizehub'
E='/dosar/scoala-romaneasca'
GE='/en/projects/ioanid-community-garden'
FE='/en/projects/facem-loc'
EE='/en/research/romanian-education'
REF='/proiecte/reforma-administratiei-publice'
AUD='/audit/metodologie'
SOC='/oportunitati-de-finantare/social-awards-2026'
WIN='https://fundatiacomunitarabucuresti.ro/noutati/cartierul-perfect-au-fost-desemnate-proiectele-castigatoare/'
VOTE='https://fundatiacomunitarabucuresti.ro/noutati/incepe-votul-public-pentru-cartierul-perfect/'
GS='https://www.icoanei-ioanid.ro/?p=7312'
UPDATE='30 decembrie 2026'
ENUPDATE='30 December 2026'
def file(route):return ROOT/(route.strip('/')+'.html' if route!='/' else 'index.html')
def read(route):return file(route).read_text()
def write(route,s):p=file(route);p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def rx(s,pattern,new,n=0):return re.sub(pattern,lambda _:new,s,count=n,flags=re.S)
def pair(s,ro,en,english=False):
    s=rx(s,r'<link\b[^>]*hreflang="[^"]*"[^>]*/?>','')
    alt=''.join(f'<link rel="alternate" hreflang="{lang}" href="{DOMAIN+url}"/>' for lang,url in [('ro',ro),('en',en),('x-default',ro)])
    s=s.replace('</head>',alt+'</head>',1)
    s=rx(s,r'<div class="languages"[^>]*>.*?</div>','')
    switch=f'<div class="languages"><a href="{ro}" lang="ro"'+('' if english else ' aria-current="page"')+'>RO</a><span>/</span><a href="'+en+'" lang="en"'+(' aria-current="page"' if english else '')+'>EN</a></div>'
    return s.replace('</header>',switch+'</header>',1)

garden_desc='Grădina de 900 m² propusă de vecinii din Icoanei–Ioanid este unul dintre proiectele câștigătoare ale programului Cartierul Perfect. Rezultatul a fost anunțat pe 11 decembrie 2026; implementarea urmează să fie documentată.'
facem_desc='UrbanizeHub propune testarea a două piațete din București. FACEM LOC a fost finalist la Cartierul Perfect, însă nu a fost selectat pentru finanțare în această ediție.'
def meta(s,desc,title=None):
    # All relevant original pages use these attributes; preserve original body tags.
    s=rx(s,r'<meta content="[^"]*" name="description"\s*/?>',f'<meta content="{escape(desc,quote=True)}" name="description"/>',1)
    s=rx(s,r'<meta content="[^"]*" property="og:description"\s*/?>',f'<meta content="{escape(desc,quote=True)}" property="og:description"/>',1)
    s=rx(s,r'data-text="[^"]*"',f'data-text="{escape(desc,quote=True)}"')
    if title:
        s=rx(s,r'<title>.*?</title>',f'<title>{escape(title)} | Proiect România</title>',1)
        s=rx(s,r'<meta content="[^"]*" property="og:title"\s*/?>',f'<meta content="{escape(title,quote=True)}" property="og:title"/>',1)
        s=rx(s,r'data-title="[^"]*"',f'data-title="{escape(title,quote=True)}"')
    return s

def result_box(title,body):
    return '<aside class="funding-deadline editorial-result" aria-label="'+escape(title,quote=True)+'"><strong>'+title+'</strong><p>'+body+'</p></aside>'

def update_ro():
    s=read(G)
    s=meta(s,garden_desc)
    s=rx(s,r'<p class="lead">.*?</p>',f'<p class="lead">{garden_desc}</p>',1)
    s=s.replace('Publicat și verificat la 29 noiembrie 2026 · Prezentare editorială Proiect România','Publicat la 29 noiembrie 2026 · Actualizat la 30 decembrie 2026 · Prezentare editorială Proiect România')
    if 'id="rezultat-cartierul-perfect"' not in s:
        s=s.replace('<div class="funding-body">','<div class="funding-body"><section id="rezultat-cartierul-perfect"><h2>Grădina este printre proiectele câștigătoare</h2><p>Pe 11 decembrie 2026, Fundația Comunitară București a publicat rezultatele programului Cartierul Perfect, finanțat de Storia. Grădina Comunitară Ioanid, propusă de GIC Icoanei-Ioanid, se numără printre cele patru inițiative comunitare selectate; în total sunt cinci proiecte câștigătoare.</p><p>Au fost evaluate 26 de propuneri, dintre care zece au ajuns la votul public. Rezultatul final a combinat evaluarea juriului (80%) și votul public (20%). Bugetul anunțat este de 804.000 lei pentru toate cele cinci proiecte, nu doar pentru grădină. Organizatorul a anunțat că vor urma contractele de finanțare și o perioadă de 12 luni pentru implementare.</p><p><strong>Stadiu la 30 decembrie:</strong> selectată pentru finanțare. Nu avem confirmare publică privind contractul individual, suma aferentă grădinii, calendarul exact al lucrărilor sau deschiderea spațiului. Vom urmări aceste etape.</p><p><a href="'+WIN+'">Anunțul oficial al rezultatelor (11 decembrie 2026) ↗</a></p></section>',1)
    s=rx(s,r'<h2>Cum poți vota până pe 6 decembrie</h2>.*?(?=<h2>Surse și transparență</h2>)','<h2>Campania de vot s-a încheiat</h2><p>Votul prin SMS a avut loc între 18 noiembrie și 6 decembrie 2026. Grădina a participat cu codul C3; inițiatorii au susținut în aceeași campanie și <a href="'+F+'">FACEM LOC</a> (S3), finalist la categoria strategică. Votarea este închisă. FACEM LOC nu figurează printre câștigătorii ediției; câștigătorul categoriei strategice a fost Căuzași 2030.</p>')
    s=s.replace('Data verificării: 29 noiembrie 2026. Articolul va fi actualizat după 6 decembrie, iar rezultatul va fi adăugat când îl vor anunța organizatorii.','Ultima verificare editorială: 30 decembrie 2026. Rezultatul se bazează pe anunțul oficial al Fundației Comunitare București.')
    write(G,pair(s,G,GE))
    s=meta(read(F),facem_desc)
    s=rx(s,r'<p class="lead">.*?</p>',f'<p class="lead">{facem_desc}</p>',1)
    s=s.replace('Publicat și verificat la 29 noiembrie 2026 · Prezentare editorială Proiect România','Publicat la 29 noiembrie 2026 · Actualizat la 30 decembrie 2026 · Prezentare editorială Proiect România')
    s=rx(s,r'<h2>Vot comun până pe 6 decembrie 2026</h2>.*?(?=<h2>Surse și transparență</h2>)','<section id="rezultat-cartierul-perfect"><h2>Rezultatul selecției din 11 decembrie 2026</h2><p>Votul public s-a încheiat pe 6 decembrie. FACEM LOC, finalist în categoria strategică a programului Cartierul Perfect, nu figurează printre cele cinci proiecte selectate. Singurul câștigător strategic anunțat este Căuzași 2030, al Asociației Cartier Viu. <a href="'+G+'">Grădina Comunitară Icoanei–Ioanid</a>, susținută în aceeași campanie, se numără între câștigătorii categoriei comunitare.</p><p>Această decizie privește finanțarea prin Cartierul Perfect, nu viabilitatea generală a FACEM LOC. Nu avem o confirmare privind o altă finanțare sau un calendar nou; proiectul rămâne o propunere de urmărit.</p><p><a href="'+WIN+'">Rezultatele publicate de organizator ↗</a></p></section>')
    s=s.replace('Informații verificate la 29 noiembrie 2026.','Informații verificate inițial la 29 noiembrie 2026; rezultatul actualizat la 30 decembrie 2026.')
    write(F,pair(s,F,FE))
    s=read(SOC)
    desc='Social Awards 2026 s-a încheiat. Premiile au fost acordate pe 24 noiembrie; ÎntreVecini și AER au anunțat locul I, iar CUIB locul II la categoria afaceri.'
    s=meta(s,desc)
    s=s.replace('Firmele mici și mijlocii și organizațiile neguvernamentale care au un proiect pentru comunitatea lor urbană pot câștiga până la 20.000 €. Programul se numește Social Awards 2026 și are un fond total de 90.000 €. Înscrierile sunt deschise până pe 6 noiembrie 2026, ora 23:59.','Ediția 2026 s-a încheiat. Competiția a oferit premii de până la 20.000 € pentru inițiative urbane și un fond total anunțat de 90.000 €. Termenul de înscriere a fost 6 noiembrie 2026.')
    if 'id="rezultate-social-awards"' not in s:
        s=s.replace('<div class="funding-body">','<div class="funding-body"><section id="rezultate-social-awards"><h2>Actualizare · 30 decembrie 2026</h2><p>Premierea a avut loc pe 24 noiembrie, la Cities Journey București. Printre laureați se numără ÎntreVecini (locul I, potrivit anunțului propriu), AER (locul I la categoria afaceri, potrivit fondatoarei) și bistroul CUIB din Iași (locul II la categoria IMM, 15.000 €, potrivit Ziarului de Iași). Acestea sunt exemple confirmate prin sursele indicate, nu clasamentul complet.</p><ul><li><a href="https://ro.linkedin.com/posts/intrevecini_locul-i-la-social-awards-2026-pe-24-activity-7532036827810160640-xhr2">Anunțul ÎntreVecini</a></li><li><a href="https://ro.linkedin.com/posts/ioana-cerescu-a34b6626_locul-i-la-social-awards-2026-categoria-activity-7537066890800730113-ijDa">Anunțul AER</a></li><li><a href="https://www.ziaruldeiasi.ro/stiri/cuib-din-iasi-premiat-la-nivel-national-restaurantul-sustenabil-a-castigat-15-000-de-euro-la-social-awards-2026--1915991.html">Ziarul de Iași, 3 decembrie 2026</a></li></ul><p>Informațiile de mai jos sunt păstrate ca arhivă a ediției desfășurate, nu ca apel deschis.</p></section>',1)
    s=s.replace('Cum aplicați','Cum se aplica la ediția 2026').replace('merită să aplicați','merita să aplicați la ediția respectivă').replace('Verificați condițiile în regulamentul oficial înainte de înscriere.','Consultați regulamentul pentru documentare; înscrierile sunt închise.')
    write(SOC,s)

def english_page(ro,en,title,desc,body,image):
    s=read('/en')
    s=meta(s,desc,title)
    s=rx(s,r'<link href="[^"]*" rel="canonical"\s*/?>',f'<link href="{DOMAIN+en}" rel="canonical"/>',1)
    s=rx(s,r'<meta content="[^"]*" property="og:url"\s*/?>',f'<meta content="{DOMAIN+en}" property="og:url"/>',1)
    s=rx(s,r'<meta content="[^"]*" property="og:image"\s*/?>',f'<meta content="{image}" property="og:image"/>',1)
    s=rx(s,r'<meta content="[^"]*" property="og:image:(?:width|height)"\s*/?>','')
    schema={'@context':'https://schema.org','@type':'CollectionPage' if en==EE else 'WebPage','url':DOMAIN+en,'name':title,'description':desc,'inLanguage':'en','image':image}
    s=rx(s,r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps(schema,ensure_ascii=False)+'</script>',1)
    s=rx(s,r'<main\b[^>]*>.*?</main>',body,1)
    s=s.replace('<a aria-current="page" href="/en">Home</a>','<a href="/en">Home</a>')
    s=s.replace('</head>','<link rel="stylesheet" href="/assets/funding.css"/></head>',1)
    return pair(s,ro,en,True)

def translate_pages():
    info=[
      (GE,G,'Icoanei–Ioanid Community Garden','Residents’ proposal for a 900 m² community garden in Bucharest was selected in the Cartierul Perfect programme on 11 December 2026.',
       '<figure style="margin:1.5rem 0"><img src="/assets/img/ioanid-agora.webp" alt="Proposed meeting area in the community garden" width="1200" height="675" style="width:100%;height:auto"><figcaption>Concept visualisation by Cresc Studio.</figcaption></figure><h2>From a derelict plot to a shared garden</h2><p>The Icoanei–Ioanid Civic Initiative Group proposes reviving the former gardens of Villa Simona Lahovary, near Dumbrava Roșie and Aurel Vlaicu streets. The roughly 900 m² site would combine raised vegetable and herb beds, a seedling greenhouse, composting, a pollinator meadow, a meeting area and sensory activities for children. Residents would help shape and care for the garden. The proposal includes accessible planting beds and educational activities with local schools.</p><h2>Result: selected for funding</h2><p>The Bucharest Community Foundation announced the results on 11 December 2026. Ioanid was one of four community projects selected; five projects were selected overall. The final assessment combined the jury ranking (80%) and the public vote (20%). Storia is providing RON 804,000 in total for all five projects. The organisers stated that funding agreements would follow and teams would have 12 months to implement their proposals.</p><p><strong>Current status:</strong> selected, not yet confirmed as completed. The individual grant amount, signed agreement, construction schedule and opening date have not been confirmed in the sources reviewed.</p><p>Voting closed on 6 December 2026. The jointly promoted <a href="'+FE+'">FACEM LOC</a> initiative was not selected in the strategic category.</p><h2>Sources and further reading</h2><ul><li><a href="'+WIN+'">Official results, Bucharest Community Foundation (11 December, Romanian)</a></li><li><a href="'+GS+'">Project organisers and design gallery (Romanian)</a></li><li><a href="'+G+'">Full Romanian article and original proposal details</a></li></ul><p>This is an English editorial summary of the original article, not a claim of affiliation or endorsement. Proiect România receives no payment for this presentation.</p>',DOMAIN+'/assets/img/ioanid-agora.webp'),
      (FE,F,'FACEM LOC — two public squares in Bucharest','UrbanizeHub’s proposal to test two public squares reached the Cartierul Perfect shortlist but was not selected for funding in that round.',
       '<figure style="margin:1.5rem 0"><img src="https://urbanizehub.com/wp-content/themes/urbanizehub-2026-v106/assets/images/facemloc/p1-proposal.webp" alt="Proposed public square at Icoanei and Pictor Arthur Verona" style="width:100%;height:auto" loading="lazy"><figcaption>UrbanizeHub concept visualisation.</figcaption></figure><h2>The idea</h2><p>UrbanizeHub proposes temporary, reversible changes at Icoanei–Pictor Arthur Verona (approximately 1,620 m²) and Schitul Dârvari (approximately 1,000 m²). Residents would discuss how they use the spaces, test layouts and decide which changes are worth keeping. Before and after the trial, the team would compare usable space, seating, footfall and how long people stay. Permanent works would require their own design, permissions and financing.</p><h2>Result: not selected in this funding round</h2><p>The public vote closed on 6 December 2026. On 11 December, the Bucharest Community Foundation named Căuzași 2030 as the strategic category winner. FACEM LOC was not among the selected projects; the jointly promoted <a href="'+GE+'">Icoanei–Ioanid Community Garden</a> was selected in the community category.</p><p>This does not establish that the proposal has been abandoned; we have no confirmation of alternative funding or a revised timetable. For participation or partnership information, contact the organisers directly.</p><h2>Sources and further reading</h2><ul><li><a href="'+WIN+'">Official results (Romanian)</a></li><li><a href="https://urbanizehub.com/facemloc/ro/">UrbanizeHub project presentation</a></li><li><a href="'+F+'">Full Romanian article</a></li></ul><p>English editorial summary; Proiect România is independent of the project organisers.</p>','https://urbanizehub.com/wp-content/themes/urbanizehub-2026-v106/assets/images/facemloc/p1-proposal.webp')]
    for en,ro,title,desc,inner,img in info:
        body=f'<main id="main"><article class="funding-article wrap"><a href="/en/projects">← Projects</a><p class="eyebrow">ENVIRONMENT &amp; COMMUNITY · BUCHAREST</p><h1>{escape(title)}</h1><p class="lead">{escape(desc)}</p><p class="meta">Updated {ENUPDATE} · English summary</p><div class="funding-body">{inner}</div></article></main>'
        write(en,english_page(ro,en,title,desc,body,img))
    entries=json.loads((ROOT/'data/educatie.json').read_text())
    details=[
        ('Part I · 1959–1989','A generation between Romania and the world','Romania earned 152 medals across 30 International Mathematical Olympiad editions in this period. The article explores the training system before 1989, the role of teachers and specialist preparation, and the later careers of selected competitors.'),
        ('Part II · 1990–2026','Who carried mathematical excellence forward?','Across 37 editions Romania recorded 215 medals. Eleven career profiles help explore what changed after the Revolution and the contributions of teachers, schools and families.'),
        ('Part III · 2006–2025','Elite achievement and foundational skills','A review of pre-university schooling, PISA and TIMSS, including what these assessments measure, educational inequalities, and the distinction between competition success and outcomes for the wider school population.'),
        ('Part IV · 1969–2026','Teachers and the Romanian school system','A look at teacher status, entry and permanent-post examinations, staffing disparities between rural and urban communities, and professional development, including digital teaching.'),
        ('Part V · 2027–2030','Romanian education in 2030','A proposed reform programme: regional mentoring, diaspora expertise, responsible AI use and curriculum renewal. The first-stage cost of €202,000 for ten schools is a modelled estimate, not an approved allocation.'),
        ('Part VI · 1990–2026','Romania’s universities, 1990–2026','Higher education after 1989: the expansion of public and private universities, accreditation, the baccalaureate, state funding and tuition fees, graduate employment and international rankings. The study distinguishes historical evidence from recent surveys and outlines follow-up research in 2027.'),
        ('Part VII · 1990–2026','Master’s and doctoral studies in Romania, 1990–2026','What it means to pursue a master’s or doctorate in Romania: the Bologna transition, historical and recent enrolments, funding, completion and dropout, graduate careers and international research capacity. A separate future study will examine academic integrity.')
    ]
    cards=''
    for j,i in enumerate(entries):
        if j==5: cards+='</div><h3>Higher education and research</h3><div class="directory-grid">'
        part,title,summary=details[j] if j<len(details) else ('New study · Romanian',i['title'],'The complete article is available in Romanian; an English summary has not yet been published.')
        cards+=f'<article class="directory-card"><p class="directory-category">{escape(part)}</p><h2><a href="{i["path"]}" >{escape(title)}</a></h2><p class="directory-description">{escape(summary)}</p><a class="home-text-link" href="{i["path"]}">Read full article (Romanian) →</a></article>'
    title='Romanian education: the research dossier'
    desc='Research on mathematics Olympiads, foundational learning, teacher careers, education reform, universities and advanced studies.'
    fb='https://www.facebook.com/sharer/sharer.php?u='+quote(DOMAIN+EE,safe='')
    body=f'<main id="main"><section class="wrap education-hub-intro"><a class="education-hub-back" href="/en">← Home</a><p class="eyebrow">RESEARCH · EDUCATION</p><h1>{title}</h1><p class="lead">{desc}</p><p class="education-hub-context">The summaries below introduce each article in English; the full studies and their sources remain in Romanian. The dossier includes higher education and advanced studies.</p><p class="education-hub-context"><strong>Overall finding:</strong> Olympiad excellence does not guarantee foundational skills across the whole generation. Teaching quality, equity and university capacity matter together. Foundational learning takes priority; digitalisation and research are complementary. The data alone do not establish causation.</p><p class="education-hub-context"><strong>Updated 2 January 2027:</strong> The 2027 permanent-post examination is not blocked by the general public-sector recruitment freeze. Ordinance 54/2026 exempted teaching posts; only a version of Ordinance 72/2026 circulated to the press omitted that exemption. The published text retains it (Article 13, point 1). Vacancies, rules and approved budgets still apply. Two matching third-party reproductions of the Official Gazette were checked; direct official access is not yet confirmed. <a href="/proiecte/profesorul-si-scoala-romaneasca-1969-2026#actualizare-titularizare-2027">Timeline and sources (Romanian)</a>.</p><p class="education-hub-context"><strong>Method:</strong> Each article identifies its sources, dates and populations. ChatGPT, Claude and Gemini assisted editorial review; they are not legal or statistical sources. <a href="/contact">Corrections and contributions</a>.</p><div class="education-hub-share"><a class="btn" href="{fb}" target="_blank" rel="noopener noreferrer">Share on Facebook</a><p>{len(entries)} published studies</p></div></section><section class="wrap directory-results"><div class="home-section-heading"><h2>Explore the studies</h2></div><h3>Pre-university education · Parts I–V</h3><div class="directory-grid">{cards}</div><p><a href="{E}">View the original Romanian dossier →</a></p></section></main>'
    write(EE,english_page(E,EE,title,desc,body,DOMAIN+'/assets/img/dosar-scoala-clasa.webp'))
    write(E,pair(read(E),E,EE))

def update_home_and_directory():
    ro=read('/')
    ro=ro.replace('Vecinii propun să transforme 900 m² într-o grădină cu straturi de cultivare și un loc de întâlnire. Proiectul este finalist în programul Cartierul Perfect.','Proiect câștigător la Cartierul Perfect, anunțat pe 11 decembrie 2026. Vecinii vor să transforme 900 m² într-o grădină comunitară; urmărim implementarea.')
    ro=ro.replace('UrbanizeHub propune ca vecinii să testeze amenajări temporare în două piațete din București și să decidă împreună ce merită păstrat.','Două piațete propuse pentru testare împreună cu vecinii. Finalist la Cartierul Perfect, FACEM LOC nu a fost selectat pentru finanțare în această ediție.')
    ro=ro.replace('Toate cele 25 proiecte și inițiative','Toate cele 27 proiecte și inițiative')
    write('/',ro)
    en=read('/en')
    # Mirror the live Romanian homepage, not an obsolete English layout.
    if 'education-dossier-teaser' not in en:
        teaser=re.search(r'<section class="wrap education-dossier-teaser".*?</section>',ro,re.S).group(0)
        teaser=teaser.replace(E,EE).replace('Școala<br/> românească','Romanian<br/> education').replace('De la medaliile olimpicilor și rezultatele PISA la universități și cariere. Ce ne spune educația despre viitorul României?','From Olympiad medals and PISA results to universities and careers. What can education tell us about Romania’s future?').replace('Citește dosarul complet','Explore the dossier').replace('Distribuie pe Facebook','Share on Facebook').replace('Citește dosarul Școala românească','Explore the Romanian education dossier').replace('Imagine ilustrativă generată cu AI: o sală de clasă, bănci, cărți și un caiet de matematică.','AI-generated illustration of a classroom, desks, books and a mathematics notebook.').replace('Imagine ilustrativă · AI','AI illustration').replace(quote(DOMAIN+E,safe=''),quote(DOMAIN+EE,safe=''))
        teaser=re.sub(r'DOSAR TEMATIC · (\d+) ARTICOLE',r'RESEARCH DOSSIER · \1 STUDIES',teaser)
        if 'Romanian<br/>' not in teaser: teaser=rx(teaser,r'(<h2 id="olympiad-series-title"><a[^>]*>).*?</a></h2>',f'<h2 id="olympiad-series-title"><a href="{EE}">Romanian<br/> education</a></h2>',1)
        reform=f'<section class="wrap" style="padding:28px 0"><a href="{REF}" style="display:block;padding:26px;border-radius:14px;border:1px solid #d6e1ed;background:#f2f6fa;text-decoration:none;color:#173f68"><span style="font-size:.85rem;font-weight:700;letter-spacing:.08em">PUBLIC ADMINISTRATION REFORM</span><h2 style="margin:10px 0">Reforming Romania’s public administration →</h2><p style="margin:0">Regionalisation, public institutions, overlapping responsibilities and official documents. Research collection in Romanian.</p></a></section>'
        audit=f'<section aria-label="Public institutions audit" class="wrap" style="padding:18px 20px;margin:24px auto;border:1px solid #d3dedc;border-radius:12px"><p class="eyebrow">INSTITUTIONAL TRANSPARENCY</p><h2 style="margin:8px 0"><a href="{AUD}">Auditing public institutions: what we examine and how</a></h2><p>Updated 23 December 2026: nine requests recorded, eight with a response or institutional position. Read the original documents, methodology and unresolved questions (Romanian).</p><p><a href="{AUD}">Methodology (RO)</a> · <a href="/audit/cereri-544">Requests register (RO)</a> · <a href="/audit/pnrr-tinta-443">Recovery plan target 443 (RO)</a></p></section>'
        en=re.sub(r'(<section\b[^>]*class="wrap editorial-hero"[^>]*>)',lambda m:reform+'\n'+m[0],en,count=1)
        en=en.replace('<section class="home-mission">',teaser+'\n'+audit+'\n<section class="home-mission">',1)
    def feature(route,title,desc,img,alt):
        return f'<article class="home-feature"><div class="home-feature-photo"><a href="{route}"><img src="{img}" alt="{escape(alt,quote=True)}" width="1200" height="675" loading="lazy" decoding="async"/></a></div><div class="home-feature-copy"><p class="eyebrow">Environment &amp; community · Bucharest</p><h3><a href="{route}">{title}</a></h3><p>{desc}</p><a class="home-text-link" href="{route}">Explore the project →</a></div></article>'
    if GE not in en:
        garden=feature(GE,'Icoanei–Ioanid Community Garden','Selected for funding in Cartierul Perfect on 11 December 2026. A proposed 900 m² garden for residents; implementation remains to be confirmed.','/assets/img/ioanid-agora.webp','Cresc Studio visualisation of the proposed garden')
        facem=feature(FE,'FACEM LOC','Two public squares proposed for temporary trials. Shortlisted, but not selected in the Cartierul Perfect funding round.','https://urbanizehub.com/wp-content/themes/urbanizehub-2026-v106/assets/images/facemloc/p1-proposal.webp','UrbanizeHub concept visualisation')
        zi=feature('/proiecte/ziromania','ZiRomania.ro — stories from Romania','Eduard Tecșan shares stories about people, villages and traditions. Read the original Romanian article.','/assets/img/ziromania-eduard-tecsan.jpg','Eduard Tecșan with Rășinari village in the background') .replace('Environment &amp; community · Bucharest','Culture &amp; community · RO')
        en=en.replace('<article class="home-feature">','<div class="home-feature-grid">'+garden+'<article class="home-feature">',1)
        en=en.replace('<div class="directory-grid editorial-project-grid">',zi+facem+'<div class="directory-grid editorial-project-grid">',1)
        en=en.replace('<div class="directory-grid editorial-project-grid">','</div><div class="directory-grid editorial-project-grid">',1)
    count=len(json.loads((ROOT / 'data/educatie.json').read_text()))
    en=re.sub(r'RESEARCH DOSSIER · \d+ STUDIES',f'RESEARCH DOSSIER · {count} STUDIES',en)
    en=en.replace('From Olympiad medals to PISA results. What can Romania’s schools tell us about the country’s future?','From Olympiad medals and PISA results to universities and careers. What can education tell us about Romania’s future?')
    en=en.replace('All 25 projects and initiatives','All 27 projects and initiatives')
    write('/en',en)
    replacements=[('Două piațete testate împreună cu vecinii.','Două piațete propuse pentru testare; finalist, neselectat pentru finanțare în ediția 2026.'),('Vecinii propun o grădină comunitară de 900 m² în București.','Grădină comunitară de 900 m², selectată pentru finanțare la 11 decembrie 2026.')]
    for route in ('/proiecte','/initiative-cetatenesti'):
        s=read(route)
        for a,b in replacements:s=s.replace(a,b)
        if route=='/proiecte' and 'class="directory-research-link"' not in s:
            s=s.replace('<div class="directory-grid">',f'<p class="directory-research-link"><a href="{E}">Dosarul Școala românească — toate articolele →</a></p><div class="directory-grid">',1)
        write(route,s)
    s=read('/en/projects')
    cards=[
      (GE,'Icoanei–Ioanid Community Garden','A 900 m² community garden selected for funding on 11 December 2026.','Icoanei–Ioanid Civic Initiative Group','mediu',False),
      (FE,'FACEM LOC','Two proposed public squares; shortlisted, but not selected in this funding round.','UrbanizeHub','mediu',False),
      ('/proiecte/romania-administrativa-2035','Administrative Romania 2035','Digital services before municipal mergers: a reform roadmap.','Proiect România','democratie',True),
      ('/proiecte/combaterea-dezinformarii-online','Countering online disinformation','Collaborative digital investigations and civic resilience.','Alliance4Europe · Expert Forum','democratie',True)]
    additions=''
    for url,title,desc,author,cat,roonly in cards:
        if f'href="{url}"' in s:continue
        label=('Environment &amp; community' if cat=='mediu' else 'Democracy')+(' · RO' if roonly else '')
        additions+=f'<article class="directory-card" data-category="{cat}"><div class="directory-mark"><div class="editorial-visual visual-type tone-{cat}"><strong>{escape(title)}</strong></div></div><p class="directory-category">{label}</p><h2><a href="{url}">{escape(title)}</a></h2><p class="directory-description">{escape(desc)}</p><p class="directory-author">{escape(author)}</p></article>'
    s=s.replace('<div class="directory-grid">','<div class="directory-grid">'+additions,1)
    if 'class="directory-research-link"' not in s:s=s.replace('<div class="directory-grid">',f'<p class="directory-research-link"><a href="{EE}">Romanian education dossier — studies with English summaries →</a></p><div class="directory-grid">',1)
    write('/en/projects',s)

def navigation():
    for p in ROOT.rglob('*.html'):
        if any(x in p.relative_to(ROOT).parts for x in ('docs','tools','node_modules','.git')):continue
        s=p.read_text()
        if not re.search(r'<nav[^>]+class="site-nav"',s):continue
        en=bool(re.search(r'<html\b[^>]*lang="en"',s))
        label='Research' if en else 'Dosare'
        routes=[(EE,'Romanian education') if en else (E,'Școala românească'),(REF,'Public administration reform (RO)' if en else 'Reforma administrației publice'),(AUD,'Public institutions audit (RO)' if en else 'Auditul instituțiilor publice')]
        links=''.join(f'<a href="{url}">{escape(title)}</a>' for url,title in routes)
        group=f'<details class="nav-projects nav-research"><summary>{label} <span aria-hidden="true">⌄</span></summary><div class="nav-project-panel">{links}</div></details>'
        nav=re.search(r'<nav[^>]+class="site-nav"[^>]*>.*?</nav>',s,re.S)
        if not nav:continue
        n=nav.group()
        if 'nav-research' not in n:
            n=n.replace('</details>','</details>'+group,1)
        if en and 'href="/en/projects#educatie"' in n and EE not in n.split('</details>')[0]:
            n=n.replace('<a href="/en/projects#educatie">Education <span aria-hidden="true">↗</span></a>','<a href="/en/projects#educatie">Education <span aria-hidden="true">↗</span></a><a href="'+EE+'">Romanian education dossier</a>',1)
        elif not en and 'href="/proiecte#educatie"' in n and E not in n.split('</details>')[0]:
            n=n.replace('<a href="/proiecte#educatie">Educație <span aria-hidden="true">↗</span></a>','<a href="/proiecte#educatie">Educație <span aria-hidden="true">↗</span></a><a href="'+E+'">Dosarul Școala românească</a>',1)
        s=s[:nav.start()]+n+s[nav.end():]
        rel=p.relative_to(ROOT).as_posix()
        if '/assets/homepage.css?v=' in s:
            s=re.sub(r'/assets/homepage\.css\?v=[^"]+','/assets/homepage.css?v=20261230-bilingual',s)
        s=re.sub(r'/assets/site\.js(?:\?rev=[^"]+)?(?=")','/assets/site.js?rev=20261230-bilingual',s)
        p.write_text(s)
    cfg=ROOT/'vercel.json';v=json.loads(cfg.read_text())
    for route in (EE,GE,FE):
        if not any(x['source']==route for x in v['rewrites']):v['rewrites'].append({'source':route,'destination':route+'.html'})
        if not any(x['source']==route+'.html' for x in v['redirects']):v['redirects'].append({'source':route+'.html','destination':route,'statusCode':301})
    cfg.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
    sm=ROOT/'sitemap.xml';s=sm.read_text()
    for route in (EE,GE,FE):
        if DOMAIN+route+'</loc>' not in s:s=s.replace('</urlset>',f'<url><loc>{DOMAIN+route}</loc><lastmod>2026-12-30</lastmod></url></urlset>')
    for route in (G,F,SOC,'/en','/en/projects','/proiecte','/initiative-cetatenesti'):
        s=re.sub(r'(<url><loc>'+re.escape(DOMAIN+route)+r'</loc>)(?:<lastmod>[^<]*</lastmod>)?',r'\g<1><lastmod>2026-12-30</lastmod>',s)
    sm.write_text(s)

if __name__=='__main__':
    update_ro()
    translate_pages()
    update_home_and_directory()
    navigation()
