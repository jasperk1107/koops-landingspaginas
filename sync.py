"""Zet de concept-landingspagina's van Koops klaar voor GitHub Pages. Daarna: git add -A, commit, push."""
import re,shutil,pathlib,urllib.parse
D=pathlib.Path(__file__).parent; S=D/'../../clients/koops-chalets/created/landing-pages'
P={'mantelzorgwoning':'20261228_koops_mantelzorgwoning-ads','mantelzorgwoning-quiz':'20261228_koops_mantelzorgwoning-ads-quiz-in-hero','familiewoning':'20261228_koops_familiewoning-ads','familiewoning-quiz':'20261228_koops_familiewoning-ads-quiz-in-hero','mantelzorgwoning-kopen':'20261228_koops_mantelzorgwoning-seo','mantelzorgwoning-aanbod':'20261228_koops_mantelzorgwoning-voorraad'}
RB='<meta name="robots" content="noindex,nofollow">'
def rob(h): return h if 'name="robots"' in h else h.replace('<head>','<head>'+RB,1)
MAP=('mantelzorg-fotos','familiewoning-fotos','aanbod-fotos','prijsindicatie-voorbeeld')
for m in MAP: shutil.rmtree(D/m,ignore_errors=True)
nodig=set()
def zoek(h,basis):
    for x in re.findall(r'''["'(]((?:\.\./)?(?:%s)/[^"'()?#\s]+)'''%'|'.join(MAP),h): nodig.add(x.replace('../',''))
for n,b in P.items():
    h=rob((S/(b+'.html')).read_text())
    h=re.sub(r'<!--.*?-->','',h,flags=re.S); h=re.sub(r'(?m)^[ \t]*//.*\n','',h)  # interne notities niet publiceren
    if n in('mantelzorgwoning-kopen','mantelzorgwoning-aanbod'):  # onderlinge links en het menu naar de conceptadressen
        for a in('mantelzorgwoning-kopen','mantelzorgwoning-aanbod'): h=h.replace(P[a]+'.html',a+'.html')
        h=re.sub(r'(<a\b[^>]*href=")https://koopschalets\.nl/mantelzorgwoning/"',r'\1mantelzorgwoning-kopen.html"',h)
    (D/(n+'.html')).write_text(h); zoek(h,'')
for f in sorted((S/'prijsindicatie-voorbeeld').iterdir()):
    if f.name[0]!='.': nodig.add('prijsindicatie-voorbeeld/'+f.name)
    if f.suffix=='.html': zoek(f.read_text(),'')
for x in sorted(nodig):
    q=S/urllib.parse.unquote(x)
    if not q.is_file(): print('ONTBREEKT',x); continue
    (D/x).parent.mkdir(exist_ok=True)
    if q.suffix=='.html': (D/x).write_text(rob(q.read_text()))
    else: shutil.copy(q,D/x)
R=[('Mantelzorgwoning voor Google',[('mantelzorgwoning-kopen.html','Hoofdpagina: mantelzorgwoning kopen'),('mantelzorgwoning-aanbod.html','Aanbod: tweedehands en nieuw uit voorraad')]),('Mantelzorgwoning',[('mantelzorgwoning-quiz.html','Met quizvraag in de hero'),('mantelzorgwoning.html','Met knop in de hero')]),('Familiewoning',[('familiewoning-quiz.html','Met quizvraag in de hero'),('familiewoning.html','Met knop in de hero')]),('Prijsindicatie',[('prijsindicatie-voorbeeld/prijsindicatie-mantelzorgwoning.pdf','PDF mantelzorgwoning'),('prijsindicatie-voorbeeld/prijsindicatie-mantelzorgwoning-nieuw.pdf','PDF nieuwe woning'),('prijsindicatie-voorbeeld/prijsindicatie-familiewoning.pdf','PDF familiewoning'),('prijsindicatie-voorbeeld/mail-mantelzorgwoning.html','Mail mantelzorgwoning'),('prijsindicatie-voorbeeld/mail-familiewoning.html','Mail familiewoning')])]
(D/'index.html').write_text('<!DOCTYPE html><html lang="nl"><head>'+RB+'<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Concepten Koops Chalets</title><link href="https://fonts.googleapis.com/css2?family=Raleway:wght@400;600;700&display=swap" rel="stylesheet"><style>body{margin:0;background:#e7f2f3;color:#0c3b40;font:400 18px/1.5 Raleway,Arial,sans-serif}main{max-width:620px;margin:0 auto;padding:48px 20px}img{width:190px;display:block;margin-bottom:28px}h1{font-size:30px;margin:0 0 8px}h2{font-size:20px;margin:32px 0 10px}a{display:block;background:#fff;color:#0c3b40;font-weight:600;text-decoration:none;padding:16px 18px;border-radius:8px;margin-bottom:8px}a:hover,a:focus-visible{outline:2px solid #f1790a}</style></head><body><main><img src="prijsindicatie-voorbeeld/koops-logo.png" alt="Koops Chalets & Stacaravans"><h1>Concept-landingspagina\'s</h1>'+''.join(f'<h2>{k}</h2>'+''.join(f'<a href="{u}">{t}</a>' for u,t in l) for k,l in R)+'</main></body></html>')
print(len(nodig),'bestanden')
