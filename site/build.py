from html import escape as e
from os import getenv
from shutil import copytree
from pathlib import Path
from urllib.parse import quote
from content import HE, EN

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
INDEXABLE = getenv('BERKOBOT_INDEX') == '1'
ROBOTS = '' if INDEXABLE else '<meta name="robots" content="noindex,nofollow">'
VERIFICATION_TAGS = (
 ('google-site-verification', 'GOOGLE_SITE_VERIFICATION'),
 ('facebook-domain-verification', 'FACEBOOK_DOMAIN_VERIFICATION'),
)
LEGAL = (
 ('https://legal.berkobot.com/', 'privacy'),
 ('https://legal.berkobot.com/terms', 'terms'),
 ('https://legal.berkobot.com/data-deletion', 'delete'),
)
PHONE_NUMBER = '972505889194'
PHONE = f'https://wa.me/{PHONE_NUMBER}'
PRODUCTS = ('automation','whatsapp','software','ai')
ICONS = {
 'chat':'<path d="M21 11.5a8.5 8.5 0 0 1-8.5 8.5 8.7 8.7 0 0 1-3.4-.7L4 21l1.7-4.9a8.5 8.5 0 1 1 15.3-4.6Z"/><path d="M9 12h.01M12.5 12h.01M16 12h.01" stroke-width="2.7"/>',
 'bolt':'<path d="m13 2-9 12h7l-1 8 10-12h-7l1-8z"/>',
 'layout':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M15 9v11M7 6.5h.01M10 6.5h.01"/>',
 'ai':'<path d="M12 2v5m0 10v5M2 12h5m10 0h5M5 5l3 3m8 8 3 3M19 5l-3 3m-8 8-3 3"/><path d="m12 8 4 4-4 4-4-4z"/>',
 'card':'<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M7 15h3"/>',
 'file':'<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9Zm0 0v6h6M8 13h8m-8 4h6"/>',
 'check':'<path d="m5 12 4 4L19 6"/>',
 'head':'<circle cx="12" cy="7" r="3"/><path d="M5 20v-2a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v2"/>',
 'menu':'<path d="M4 6h16M4 12h16M4 18h16"/>',
}
SERVICE_ICONS = ('bolt','chat','layout','ai')

def ico(key):
 return f'<svg aria-hidden="true" class="ico" viewBox="0 0 24 24">{ICONS[key]}</svg>'

def button(url, text, alt=False):
 return f'<a class="button{" secondary" if alt else ""}" href="{e(url,quote=True)}">{e(text)}</a>'

def brand(root):
 return f'<a class="brand" dir="ltr" href="{root}"><img src="/assets/berkobot-logo.png" width="182" height="40" alt="Berkobot"></a>'

def heading(title, desc):
 return f'<div class="section-head"><h2>{e(title)}</h2><p>{e(desc)}</p></div>'

def frame(lang, c, root, route, title, description, main):
 prefix = root.rstrip('/')
 other = ('/en' if lang == 'he' else '') + '/' + route
 links = [(f'{prefix}/solutions/',c['nav'][0]),(f'{prefix}/projects/',c['nav'][1]),(f'{root}#process',c['nav'][2]),(f'{prefix}/about/',c['nav'][3])]
 nav = ''.join(f'<a href="{url}">{e(label)}</a>' for url,label in links)
 privacy = ''.join(f'<a href="{url}">{e(c[key])}</a>' for url,key in LEGAL)
 verification = ''.join(
  f'<meta name="{name}" content="{e(value,quote=True)}">'
  for name,var in VERIFICATION_TAGS
  if route == '' and (value := getenv(var,'').strip())
 )
 canonical = f'<link rel="canonical" href="https://berkobot.com{root}{route}">' if INDEXABLE else ''
 return f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if lang=='he' else 'ltr'}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#0b0b17">
{ROBOTS}{verification}{canonical}<meta name="description" content="{e(description,quote=True)}"><title>{e(title)} | Berkobot</title><link rel="icon" type="image/png" sizes="180x180" href="/assets/berkobot-icon.png"><link rel="apple-touch-icon" href="/assets/berkobot-icon.png"><link rel="stylesheet" href="/assets/site.css?v=3"><link rel="stylesheet" href="/assets/lab.css"><script src="/assets/site.js" defer></script><script src="/assets/lab.js" defer></script></head>
<body><a class="skip" href="#main">{c['skip']}</a>
<header class="header"><div class="wrap top">{brand(root)}<nav id="navigation" aria-label="{c['menu']}">{nav}</nav>
<div class="nav-actions"><a class="language" dir="ltr" href="{other}" hreflang="{'en' if lang=='he' else 'he'}" lang="{'en' if lang=='he' else 'he'}" aria-label="{'English' if lang=='he' else 'עברית'}">{'EN' if lang=='he' else 'עב'}</a>{button(prefix+'/contact/',c['cta'])}<button type="button" class="menu" aria-label="{c['menu']}" aria-expanded="false" aria-controls="navigation">{ico('menu')}</button></div></div></header>
<main id="main">{main}</main>
<footer class="wrap footer"><div>{brand(root)}<p>{c['meta']}</p></div><div class="footer-links">{nav}<a href="{prefix}/contact/">{c['contact']}</a></div><div class="footer-links">{privacy}<a href="{prefix}/legal/">{e(c["legal"]["title"])}</a><a dir="ltr" href="mailto:office@berkobot.com">office@berkobot.com</a></div></footer></body></html>'''

def diagram(c):
 keys = ('chat','file','card','layout')
 nodes = ''.join(f'<div class="node n{i}">{ico(key)}<span>{e(text)}</span></div>' for i,(key,text) in enumerate(zip(keys,c['nodes']),1))
 paths = (
  'M480 73H437Q411 73 411 97V131Q411 149 390 149H350',
  'M480 250H437Q411 250 411 226V195Q411 177 390 177H350',
  'M250 149H210Q189 149 189 131V97Q189 73 163 73H120',
  'M250 177H210Q189 177 189 195V226Q189 250 163 250H120',
 )
 wires = ''.join(f'<path d="{path}"/><path class="wire-pulse pulse-{index}" d="{path}" pathLength="100"/>'
                 for index, path in enumerate(paths))
 return f'''<div class="diagram" data-circuit><div class="diagram-head"><strong>{c['diagram']}</strong>
 <button type="button" class="circuit-button" data-active="{c['lab']['hero_active']}" hidden>{ico('bolt')}<span>{c['lab']['hero_button']}</span></button></div>
 <div class="diagram-map" dir="rtl"><svg class="wires" aria-hidden="true" viewBox="0 0 600 318" preserveAspectRatio="none">{wires}</svg>
 {nodes}<div class="node core"><img src="/assets/logo-mark.png" width="42" height="53" alt=""><b>Berkobot</b></div></div>
 <div class="diagram-caption">{ico('check')}{c['diagram_caption']}</div></div>'''

def demo(c):
 lab = c['lab']
 tabs = []
 panels = []
 for n, (title, messages, steps) in enumerate(c['demos']):
  selected = str(n == 0).lower()
  tabs.append(f'<button id="demo-tab-{n}" role="tab" type="button" aria-selected="{selected}" aria-controls="demo-panel-{n}" tabindex="{0 if n == 0 else -1}">{e(title)}</button>')
  chat = ''.join(f'<p class="bubble{" customer" if i == 0 else ""}">{e(message)}</p>' for i, message in enumerate(messages))
  rows = ''.join(f'<li><span class="step-light" aria-hidden="true"></span><span>{e(label)}</span><strong data-result="{e(status,quote=True)}">{e(status)}</strong></li>' for label, status in steps)
  brief = f"{lab['brief']} {title}.\n" + '\n'.join(f'• {label}' for label, _ in steps)
  whatsapp = button(PHONE + '?text=' + quote(brief), lab['send'])
  panels.append(f'''<div id="demo-panel-{n}" role="tabpanel" aria-labelledby="demo-tab-{n}" tabindex="0"{' hidden' if n else ''}>
  <div class="lab-toolbar" hidden><button class="button lab-run" type="button">{ico('bolt')}<span>{lab['run']}</span></button>
  <span class="run-status" role="status"><i></i><span>{lab['ready']}</span></span></div>
  <div class="lab-stage"><div class="lab-window chat-view"><h3>{ico('chat')}{c['customer_side']}</h3>
  <div class="lab-messages"><p class="lab-waiting" hidden>{lab['waiting']}</p>{chat}</div></div>
  <div class="lab-window team-view"><h3>{ico('layout')}{c['team_side']}</h3><ol>{rows}</ol></div></div>
  <div class="lab-outcome"><strong>{lab['summary']}</strong><div class="buttons">{whatsapp}
  <button type="button" class="button secondary lab-export" hidden>{lab['export']}</button></div></div></div>''')
 attrs = ' '.join(f'data-{key}="{e(lab[key],quote=True)}"' for key in ('run','again','running','ready','done','queued','active'))
 csv_step,csv_result = lab['csv']
 return f'''<section class="wrap section" id="demo">{heading(lab['title'],lab['intro'])}
 <div class="demo lab" {attrs} data-csv-step="{csv_step}" data-csv-result="{csv_result}">
 <div class="demo-bar"><div role="tablist" aria-label="{e(lab['title'],quote=True)}">{''.join(tabs)}</div>
 <span class="demo-label">{c['example']}</span></div>{''.join(panels)}</div></section>'''

def services(c,prefix,overview):
 cards=[]
 for key,icon,(title,summary,example,scope) in zip(PRODUCTS,SERVICE_ICONS,c['services']):
  more=button(f'{prefix}/solutions/#{key}',c['details'],True) if overview else f'<p>{e(example)}</p><strong>{e(scope)}</strong>'
  cards.append(f'<article class="card" id="{key}">{ico(icon)}<h3>{e(title)}</h3><p>{e(summary)}</p>{more}</article>')
 return '<div class="cards">'+''.join(cards)+'</div>'

def case(c,prefix,overview):
 flow=''.join(f'<li>{ico(i)}{e(t)}</li>' for i,t in zip(('file','card','chat','layout'),c['case_flow']))
 story=''.join(f'<article class="card"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t,d in c['case_story'])
 title=c['case_title']; label=c['case_label']
 return f'<div class="case"><div><span class="eyebrow">{label}</span><h2>{title}</h2><p>{c["case_body"]}</p>{button(prefix+"/projects/",c["case_link"],True) if overview else ""}</div><ol class="flow">{flow}</ol></div>'+('' if overview else f'<div class="cards three case-story">{story}</div>')

def about(c,prefix,overview):
 return f'<div class="about"><div><h2>{c["about_title"]}</h2><p>{c["about_intro"]}</p>{"" if overview else f"<p>{c['about_body']}</p>"}</div>{button(prefix+"/about/",c["nav"][3],True) if overview else button(prefix+"/contact/",c["cta"])}</div>'

def close(c,prefix):
 return f'<section class="wrap section closing"><div><h2>{c["contact_title"]}</h2><p>{c["contact_intro"]}</p></div><div class="buttons">{button(prefix+"/contact/",c["cta"])}{button(PHONE+"?text="+quote(c["hello"]),c["whatsapp"],True)}</div></section>'

def generate(lang,c,root):
 prefix=root.rstrip('/')
 proof=''.join(f'<span>{ico(i)}{e(t)}</span>' for i,t in zip(('head','check','bolt'),c['proof']))
 method=''.join(f'<article class="card"><h3>{e(t)}</h3><p>{e(d)}</p></article>' for t,d in c['method'])
 home=f'''<div class="hero-shell"><section class="wrap hero"><div class="hero-copy"><span class="eyebrow">{c['lead']}</span><h1>{c['headline'][0]}<span>{c['headline'][1]}</span></h1><p>{c['intro']}</p><div class="buttons">{button(prefix+'/contact/',c['cta'])}{button('#demo',c['lab']['hero_link'],True)}</div></div>{diagram(c)}</section></div>
<div class="wrap proof">{proof}</div><section class="wrap section" id="solutions">{heading(c['services_title'],c['services_intro'])}{services(c,prefix,True)}</section>{demo(c)}
<section class="wrap section">{heading(c['work_title'],c['work_intro'])}{case(c,prefix,True)}</section>
<section class="wrap section" id="process">{heading(c['method_title'],c['method_intro'])}<div class="cards three">{method}</div></section>
<section class="wrap section">{about(c,prefix,True)}</section>{close(c,prefix)}'''
 def inner(title,description,body):
  return f'<section class="wrap inner"><header><a class="back" href="{root}">{c["home"]}</a><h1>{e(title)}</h1><p>{e(description)}</p></header>{body}</section>'
 whatsapp=PHONE+'?text='+quote(c['hello'])
 mail='mailto:office@berkobot.com?subject='+quote(c['mail_subject'])
 legal_info = c['legal']
 documents = ''.join(
  f'<article class="card"><h2><a href="{url}">{e(c[key])}</a></h2><p>{e(summary)}</p></article>'
  for (url,key),summary in zip(LEGAL,legal_info['documents'])
 )
 legal_body = f'<div class="cards three legal-documents">{documents}</div>'
 if legal_info['language']:
  legal_body += f'<p class="legal-note">{e(legal_info["language"])}</p>'
 legal_body += f'<p class="legal-note">{e(legal_info["demo"])} <a href="mailto:office@berkobot.com">office@berkobot.com</a></p>'
 form=f'''<div class="contact-grid"><form id="brief" data-wa="{PHONE}" data-intro="{e(c['form_hello'],quote=True)}"><h2>{c['cta']}</h2>
<label>{c['name']}<input name="name" autocomplete="name" required maxlength="100"></label>
<label>{c['business']}<input name="business" autocomplete="organization" maxlength="120"></label>
<label>{c['message']}<textarea name="message" rows="5" required maxlength="700"></textarea></label>
<button class="button" type="submit">{c['send']}</button><p class="form-hint">{c['hint']}</p></form>
<aside class="card contact-options">{button(whatsapp,c['whatsapp'],True)}{button(mail,c['email_link'],True)}{button('tel:+'+PHONE_NUMBER,c['lab']['call'],True)}<a dir="ltr" href="mailto:office@berkobot.com">office@berkobot.com</a></aside></div>'''
 pages={
  '': (c['lead'],c['intro'],home),
  'solutions/':(c['services_title'],c['services_intro'],inner(c['services_title'],c['services_intro'],services(c,prefix,False))+close(c,prefix)),
  'projects/':(c['work_title'],c['case_body'],inner(c['work_title'],c['work_intro'],case(c,prefix,False))+close(c,prefix)),
  'about/':(c['nav'][3],c['about_intro'],inner(c['nav'][3],c['lead'],about(c,prefix,False))+close(c,prefix)),
  'contact/':(c['contact'],c['contact_intro'],inner(c['contact_title'],c['contact_intro'],form)),
  'legal/':(legal_info['title'],legal_info['description'],inner(legal_info['title'],legal_info['description'],legal_body)),
 }
 for route,(title,desc,main) in pages.items():
  destination=OUT / (root+route).strip('/') / 'index.html'
  destination.parent.mkdir(parents=True,exist_ok=True)
  destination.write_text(frame(lang,c,root,route,title,desc,main),encoding='utf-8')

copytree(ROOT / 'assets', OUT / 'assets', dirs_exist_ok=True)
generate('he',HE,'/')
generate('en',EN,'/en/')

# Preserve links to pages from the previous site.
(OUT / '_redirects').write_text(
    '/product /solutions/ 301\n'
    '/product/ /solutions/ 301\n'
    '/customers /projects/ 301\n'
    '/customers/ /projects/ 301\n'
    '/privacy https://legal.berkobot.com/ 302\n'
    '/privacy/ https://legal.berkobot.com/ 302\n'
    '/terms https://legal.berkobot.com/terms 302\n'
    '/terms/ https://legal.berkobot.com/terms 302\n'
    '/data-deletion https://legal.berkobot.com/data-deletion 302\n'
    '/data-deletion/ https://legal.berkobot.com/data-deletion 302\n',
    encoding='utf-8',
)
