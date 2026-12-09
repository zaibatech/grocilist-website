# Builds the GrociList website. mode "preview": links to x/index.html (for the
# claude.ai preview); mode "site": clean links /x/ for GitHub Pages.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from legal import EFF, PRIVACY, TERMS, DELETE, SUPPORT

SRC = os.path.dirname(__file__)
mode = sys.argv[1]
OUT = sys.argv[2]
PAGES = {'': 'index', 'privacy': 'privacy', 'terms': 'terms', 'delete-account': 'delete', 'support': 'support'}

def link(slug, depth, anchor=''):
    if mode == 'site':
        return ('/' + (slug + '/' if slug else '')) + anchor
    up = '../' * depth
    return up + (slug + '/' if slug else '') + 'index.html' + anchor

def page(slug, title, desc, body, search):
    depth = 1 if slug else 0
    L = lambda s, a='': link(s, depth, a)
    assets = ('/' if mode == 'site' else '../' * depth) + 'assets/'
    canon = 'https://www.grocilist.com/' + (slug + '/' if slug else '')
    fonts = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap">'
             if mode == 'preview' else f'<link rel="stylesheet" href="{assets}fonts.css">')
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<meta name="theme-color" content="#38BA94">
<link rel="canonical" href="{canon}">
<link rel="icon" href="{assets}icon-96.png" type="image/png">
<link rel="apple-touch-icon" href="{assets}apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:url" content="{canon}"><meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}"><meta property="og:image" content="https://www.grocilist.com/assets/og.png"><meta name="twitter:card" content="summary_large_image">
{fonts}
<link rel="stylesheet" href="{assets}site.css">
</head>
<body>
<header class="top"><div class="wrap bar">
  <a class="logo" href="{L('')}"><img src="{assets}icon-96.png" alt="" width="38" height="38">GrociList</a>
  <nav class="nav" aria-label="Main">
    <a class="hide" href="{L('', '#features')}">Features</a><a class="hide" href="{L('', '#kitchen')}">Kitchen</a><a class="hide" href="{L('', '#premium')}">Premium</a><a class="hide2" href="{L('support')}">Support</a>
    <a class="btn" href="{L('', '#get')}">Get the app</a>
  </nav>
</div></header>
<main>
'''
    foot = f'''</main>
<footer><div class="wrap">
  <div class="fgrid">
    <div><a class="logo" href="{L('')}"><img src="{assets}icon-96.png" alt="" width="38" height="38">GrociList</a><p>The grocery list your whole family shares. For iPhone, iPad and Android.</p></div>
    <div><h4>App</h4><ul><li><a href="{L('', '#features')}">Features</a></li><li><a href="{L('', '#kitchen')}">Kitchen</a></li><li><a href="{L('', '#premium')}">Premium</a></li><li><a href="{L('', '#faq')}">Questions</a></li></ul></div>
    <div><h4>Help</h4><ul><li><a class="hide2" href="{L('support')}">Support</a></li><li><a href="mailto:support@zaibatech.com">support@zaibatech.com</a></li><li><a href="{L('delete-account')}">Delete account</a></li></ul></div>
    <div><h4>Legal</h4><ul><li><a href="{L('privacy')}">Privacy Policy</a></li><li><a href="{L('terms')}">Terms of Use</a></li></ul></div>
  </div>
  <div class="legal"><span>&copy; <span id="y">2026</span> Zaiba Technologies LLC. All rights reserved.</span><span>Apple, the Apple logo and App Store are trademarks of Apple Inc. Google Play is a trademark of Google LLC.</span></div>
</div></footer>
<script>{{const y=document.getElementById('y');if(y)y.textContent=new Date().getFullYear();}}</script>
</body>
</html>
'''
    links = {'delete': L('delete-account'), 'privacy': L('privacy'), 'terms': L('terms'), 'assets': assets}
    for k, v in links.items():
        body = body.replace('{' + k + '}', v)
    d = os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(head + body + foot)

def doc(h1, eff, text):
    return f'<section class="dhero"><div class="wrap"><h1>{h1}</h1><p>{eff}</p></div></section>\n<article class="wrap doc">{text}</article>\n'

home = open(os.path.join(SRC, 'home.html'), encoding='utf-8').read()
page('', 'GrociList: the grocery list your family shares', 'GrociList is the shared grocery list for families on iPhone, iPad and Android: smart search, barcode and voice, Buy Again, pantry, recipes, meal plan and spending reports. No ads, no tracking.', home,
     'The home page of GrociList, a family grocery list app for iPhone and Android. A mint-green landing page with a phone showing a shared shopping list, feature cards, a pantry and meal-plan preview, free and premium plans and questions. Like an app store landing page.')
page('privacy', 'Privacy Policy · GrociList', 'How the GrociList app collects, uses and protects your information.', doc('Privacy Policy', EFF, PRIVACY),
     'The GrociList app privacy policy: what is stored on the phone and in the account, sharing, camera and microphone use, service providers, deleting data and contact. A plain reading page.')
page('terms', 'Terms of Use · GrociList', 'The terms for using the GrociList app.', doc('Terms of Use', EFF, TERMS),
     'The GrociList terms of use: using the app, your content, shared lists, Premium subscriptions, product and recipe information, warranty and contact. A plain reading page.')
page('delete-account', 'Delete your account · GrociList', 'How to delete your GrociList account and data.', doc('Delete your GrociList account', 'In the app or by email', DELETE),
     'How to delete a GrociList account: in the app or by email, and what is deleted. A short help page.')
page('support', 'Support · GrociList', 'Help with GrociList: contact support and quick answers.', doc('How can we help?', 'GrociList support', SUPPORT),
     'GrociList support: the support email and quick answers about sharing a list, a new phone, pictures, exporting and deleting an account.')
# Not found (GitHub Pages serves /404.html).
page('404', 'Page not found · GrociList', 'This page does not exist.', '<section class="dhero" style="text-align:center;padding:110px 0 90px"><div class="wrap"><h1>This page is not on the list.</h1><p>It may have moved, or the link has a typo.</p><p style="margin-top:26px"><a class="btn dark" href="' + link('', 1) + '">Back to GrociList</a></p></div></section>',
     'A page-not-found page for the GrociList website.')
if mode == 'site':
    os.replace(os.path.join(OUT, '404', 'index.html'), os.path.join(OUT, '404.html'))
    os.rmdir(os.path.join(OUT, '404'))
    open(os.path.join(OUT, 'CNAME'), 'w').write('www.grocilist.com\n')
    open(os.path.join(OUT, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\nSitemap: https://www.grocilist.com/sitemap.xml\n')
    urls = ''.join(f'  <url><loc>https://www.grocilist.com/{p}</loc><lastmod>2026-12-09</lastmod></url>\n' for p in ['', 'support/', 'privacy/', 'terms/', 'delete-account/'])
    open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
print('built', mode, OUT)
