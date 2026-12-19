# Builds site/now-solutions/index.html: NOW Solutions photography + video (Tim, Dec 2026).
# Uses the photos, alt text, copy and videos already in capture/pv_page.py, so the two pages
# cannot disagree. Same layout classes and viewer (pv.js) as the Photography + Video page.
# Run: python3 capture/nows_page.py
import os
import pv_page as pv

E = pv.E
CH = next(c for c in pv.CHAPTERS if c['key'] == 'solutions')
ALTS = CH['alts']
# Two sets from the 10 photos: styled product sets, then texture and detail.
SETS = [
    dict(key='sets', title='Product sets', kind='Styled product photography', lead=2, nums=[2, 3, 4, 5, 9, 10],
         body='Each product gets its own set: citrus for vitamin C, coffee beans for coffee oil, soft pink for rose mist, '
              'green leaves for blemish care. Built for e-commerce, print and social.'),
    dict(key='texture', title='Texture + detail', kind='Close-up photography', lead=7, nums=[1, 6, 7, 8],
         body='Close studies of balm and cream on stone, so the product itself carries the feeling of purity and quality.'),
]
FILMS = [v for v in pv.PRODUCT_VIDEOS + pv.VIDEOS if v[1] == 'NOW Solutions']
ROLES = [
    ('Creative direction', 'Set the look for every shoot, inside NOW Solutions\' brand standards while pushing past them creatively.'),
    ('Photography', 'Styled product sets and close-up texture studies for e-commerce, print and social.'),
    ('Videography', 'Product launch films and a vertical reel for Instagram.'),
    ('Editing', 'Edited the stills and cut the films, from raw capture to final delivery.'),
    ('Storytelling', 'One story across every platform: purity, quality and wellness.'),
]
V = '20261130a'  # shared styles.css / motion.js / pv.js / consent.js version


def gallery(s, n):
    items = []
    for i in s['nums']:
        name = f'solutions-{i:02d}'; w, h = pv.DIMS[name]; alt = ALTS[i - 1]
        cls = 'pv-it' + (' lead' if i == s['lead'] else '')
        items.append(f'<button type="button" class="{cls}" data-full="../images/pv/{name}.jpg" data-alt="{E(alt)}" aria-label="Open image: {E(alt)}">'
                     f'<img src="../images/pv/{name}-800.jpg" srcset="../images/pv/{name}-800.jpg 800w, ../images/pv/{name}.jpg 1600w" '
                     f'sizes="(max-width:700px) 46vw, (max-width:1100px) 34vw, 360px" width="{w}" height="{h}" alt="{E(alt)}" loading="lazy" decoding="async"></button>')
    lead = next(i for i in items if ' lead' in i)
    rest = [i for i in items if i is not lead]
    return f'''<section class="pv-ch" id="{s['key']}" data-brand="NOW Solutions: {E(s['title'])}" aria-labelledby="{s['key']}-h">
<div class="wrap pv-ch-in">
<header class="pv-ch-head">
<p class="pv-num">{n:02d}<span>/03</span></p>
<p class="pv-brand">NOW Solutions</p>
<h2 id="{s['key']}-h">{E(s['title'])}</h2>
<p class="pv-kind">{E(s['kind'])} · {len(items)} images</p>
<p class="pv-body">{E(s['body'])}</p>
</header>
<div class="pv-gal" data-set="{s['key']}">
{lead}
<div class="pv-cols">
{chr(10).join(rest)}
</div>
</div>
</div>
</section>'''


def films():
    cards = pv.video_cards(FILMS)
    return f'''<section class="pv-ch pv-video" id="film" data-brand="NOW Solutions: Film" aria-labelledby="film-h">
<div class="wrap">
<header class="pv-vhead">
<div><p class="pv-num">03<span>/03</span></p><p class="pv-brand">NOW Solutions</p><h2 id="film-h">Film</h2></div>
<p class="pv-body">Launch films for niteZen Magnesium Body Cream and the Vitamin C skincare line, and a vertical reel for Skin Cleanser on Instagram. Shot, edited and finished from concept to final cut.</p>
</header>
<div class="pv-vgrid ns-films">
{chr(10).join(cards)}
</div>
</div>
</section>'''


n_img = len(ALTS)
roles_html = '\n'.join(f'<li><h3>{E(t)}</h3><p>{E(d)}</p></li>' for t, d in ROLES)
role_chips = ''.join(f'<li>{E(t)}</li>' for t, _ in ROLES)
desc = ('NOW Solutions photography and video by Tim Imbordino: creative direction, product and texture photography, '
        'videography, editing and storytelling for personal care and essential oils.')
lead_w, lead_h = pv.DIMS['solutions-04']

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>NOW Solutions Photography + Video | Tim Imbordino, Creative Director</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0D1015">
<link rel="canonical" href="https://design.timimbo.com/now-solutions/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="TIMIMBO">
<meta property="og:url" content="https://design.timimbo.com/now-solutions/">
<meta property="og:title" content="NOW Solutions Photography + Video | TIMIMBO">
<meta property="og:description" content="Creative direction, photography, videography, editing and storytelling for NOW Solutions personal care and essential oils.">
<meta property="og:image" content="https://design.timimbo.com/images/og-now-solutions.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="NOW Solutions rose facial mist on a white ledge against a pink wall">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="NOW Solutions Photography + Video | TIMIMBO">
<meta name="twitter:description" content="Creative direction, photography, videography, editing and storytelling for NOW Solutions personal care and essential oils.">
<meta name="twitter:image" content="https://design.timimbo.com/images/og-now-solutions.jpg">
<meta name="twitter:image:alt" content="NOW Solutions rose facial mist on a white ledge against a pink wall">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css?v={V}">
<script src="../motion.js?v={V}" defer></script>
<script src="../pv.js?v={V}" defer></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',region:['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE', 'IS', 'LI', 'NO', 'GB', 'CH'],wait_for_update:500}});gtag('consent','default',{{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});try{{var c=localStorage.getItem('tm-consent');if(c)gtag('consent','update',{{analytics_storage:c}});}}catch(e){{}}gtag('js',new Date());gtag('config','G-W7M3JPSCNG');</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-W7M3JPSCNG"></script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TH9LW2V9"></script>
<script src="../consent.js?v={V}" defer></script>
<meta name="keywords" content="Tim Imbordino, TIMIMBO, creative director, NOW Solutions, product photography, skincare photography, essential oils photography, beauty product photography, texture photography, product video, videography, video editing, brand storytelling, personal care, Chicago photographer">
<meta name="author" content="Tim Imbordino">
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"CreativeWork","name":"NOW Solutions photography + video","url":"https://design.timimbo.com/now-solutions/","description":"{desc}","author":{{"@id":"https://design.timimbo.com/#tim"}},"creator":{{"@type":"Person","@id":"https://design.timimbo.com/#tim","name":"Tim Imbordino"}},"isPartOf":{{"@type":"WebSite","url":"https://design.timimbo.com/"}}}}]}}</script>
<style>
.ns-hero-img{{display:block;width:100%;height:auto;border-radius:18px;margin:0 0 clamp(32px,4vw,56px)}}
.ns-tags{{list-style:none;padding:0;margin:20px 0 0;display:flex;flex-wrap:wrap;gap:8px}}
.ns-tags li{{font:600 13px Inter,sans-serif;padding:8px 14px;border:1px solid var(--line);border-radius:999px;color:var(--text)}}
.ns-role{{padding:var(--sec) 0;border-top:1px solid var(--raised)}}
.ns-role h2{{font:800 clamp(32px,4.4vw,60px)/1 Inter,sans-serif;letter-spacing:-.045em;margin:0 0 clamp(28px,3vw,44px)}}
.ns-roles{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px;counter-reset:r}}
.ns-roles li{{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:22px 20px;counter-increment:r}}
.ns-roles li::before{{content:"0" counter(r);display:block;font:600 12px Inter,sans-serif;letter-spacing:.14em;color:var(--accent);margin-bottom:28px}}
.ns-roles h3{{font:700 18px/1.2 Inter,sans-serif;letter-spacing:-.01em;margin:0 0 8px}}
.ns-roles p{{margin:0;color:var(--muted);font-size:15px;line-height:1.5}}
@media (max-width:1100px){{.ns-roles{{grid-template-columns:repeat(3,minmax(0,1fr))}}}}
@media (max-width:640px){{.ns-roles{{grid-template-columns:1fr}}.ns-roles li::before{{margin-bottom:12px}}}}
.pv-vgrid.ns-films .pv-vid.h{{grid-column:span 5}}
.pv-vgrid.ns-films .pv-vid.v{{grid-column:span 2}}
@media (max-width:1100px){{.pv-vgrid.ns-films .pv-vid.h{{grid-column:span 6}}.pv-vgrid.ns-films .pv-vid.v{{grid-column:span 4}}}}
@media (max-width:640px){{.pv-vgrid.ns-films .pv-vid.h{{grid-column:span 12}}.pv-vgrid.ns-films .pv-vid.v{{grid-column:span 6}}}}
</style>
</head>
<body class="ui-inter pv-page">
<a class="skip" href="#main">Skip to content</a>

<nav class="nav" aria-label="Main"><div class="wrap">
<a class="logo" href="https://timimbo.com" target="_top"><img src="../images/logo-timimbo-white.png" width="266" height="68" alt="timimbo creative"></a>
<div class="links">
<a href="../">Product</a>
<a href="../design/">Design</a>
<a class="on" href="../photo-video/" aria-current="page">Photo + Video</a>
<a href="mailto:heytim@timimbo.com">Contact</a>
</div>
</div></nav>

<main id="main">
<header class="wrap pv-hero">
<p class="eb">NOW Solutions · Photography + video</p>
<h1 class="pv-h1">Purity, quality,<br><span>wellness.</span></h1>
<img class="ns-hero-img" src="../images/pv/solutions-04.jpg" srcset="../images/pv/solutions-04-800.jpg 800w, ../images/pv/solutions-04.jpg 1600w" sizes="(max-width:1240px) 92vw, 1160px" width="{lead_w}" height="{lead_h}" alt="{E(ALTS[3])}" fetchpriority="high" decoding="async">
<div class="pv-hero-foot">
<div>
<p class="pv-lede">{E(CH['body'])}</p>
<ul class="ns-tags" aria-label="My role">{role_chips}</ul>
</div>
<dl class="pv-stats"><div><dt>Images</dt><dd>{n_img}</dd></div><div><dt>Films</dt><dd>{len(FILMS)}</dd></div></dl>
</div>
</header>

<section class="ns-role" aria-labelledby="role-h"><div class="wrap">
<p class="eb">My role</p>
<h2 id="role-h">Every frame, start to finish.</h2>
<ol class="ns-roles">
{roles_html}
</ol>
</div></section>

{chr(10).join(gallery(s, n) for n, s in enumerate(SETS, 1))}
{films()}

<section class="pv-end"><div class="wrap">
<p class="eb">More photography + video</p>
<h2>See the rest of the work.</h2>
<div class="pv-end-row"><a class="btn" href="../photo-video/">Photography + Video</a><a class="pv-src" href="{CH['url']}" target="_blank" rel="noopener">NOW Solutions on timimbo.com ↗</a><a class="pv-src" href="mailto:heytim@timimbo.com">Let's talk</a></div>
</div></section>
</main>

<footer><div class="wrap">
<span>© TIMIMBO LLC</span>
<span class="fl" style="display:flex;flex-wrap:wrap;align-items:center;gap:0 20px"><a href="https://www.linkedin.com/in/timimbo" rel="me noopener" target="_blank">LinkedIn</a><a href="https://www.instagram.com/tim.takes.pictures/" rel="me noopener" target="_blank">Instagram</a><a href="mailto:heytim@timimbo.com">heytim@timimbo.com</a></span>
</div></footer>

<dialog class="pv-lb" id="pv-lb" aria-label="Viewer">
<div class="pv-lb-top"><span id="pv-lb-cap"></span><span id="pv-lb-n"></span><button type="button" class="pv-lb-x" aria-label="Close"><svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 5l10 10M15 5L5 15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div>
<div class="pv-lb-stage" id="pv-lb-stage"></div>
<button type="button" class="pv-lb-nav prev" aria-label="Previous"><svg width="22" height="22" viewBox="0 0 20 20" aria-hidden="true"><path d="M13 4l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
<button type="button" class="pv-lb-nav next" aria-label="Next"><svg width="22" height="22" viewBox="0 0 20 20" aria-hidden="true"><path d="M7 4l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
</dialog>
</body>
</html>
'''
out = os.path.join(pv.ROOT, '..', 'site', 'now-solutions', 'index.html')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w').write(page)
print('wrote', out, n_img, 'images', len(FILMS), 'films')
