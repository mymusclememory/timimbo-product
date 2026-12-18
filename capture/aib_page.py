# Builds site/design/aib/index.html: American Institute of Balance case study (Tim, Dec 2026).
# Source: Tim's deck "AIB Strategy.pdf" (10 slides, July 2023 file date). Every fact on the page comes
# from it. The deck names no typefaces: Montserrat and Merriweather were identified by matching the
# artwork against the Google Fonts (Dec 2026) and are loaded on this page only, inside the type cards.
# Role per Tim (Dec 2026): Creative Strategy, Creative Direction.
# Light theme in site/design/aib/aib.css, parallax and progress in aib.js (own ?v, AV below).
# Images in site/images/aib/ (WebP, -800 variants), sizes in capture/aib-dims.json.
# Run: python3 capture/aib_page.py
import json, html, os
ROOT = os.path.dirname(os.path.abspath(__file__))
DIMS = json.load(open(os.path.join(ROOT, 'aib-dims.json')))
E = html.escape
V = '20261130a'    # shared styles.css / pv.js / consent.js
AV = '20261218c'   # aib.css / aib.js
IMG = '../../images/aib/'
ASSET = '../../assets/case-studies/aib/'

def ph(text):
    return f'<span class="aib-ph">[PLACEHOLDER: {E(text)}]</span>'

def img(name, alt, sizes, cls='', lazy=True, prio=False):
    w, h = DIMS[name]
    small = os.path.exists(os.path.join(ROOT, '..', 'site', 'images', 'aib', name + '-800.webp'))
    srcset = f' srcset="{IMG}{name}-800.webp 800w, {IMG}{name}.webp {w}w" sizes="{sizes}"' if small else ''
    extra = ' loading="lazy"' if lazy else ''
    if prio: extra += ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ''
    return f'<img{c} src="{IMG}{name}.webp"{srcset} width="{w}" height="{h}" alt="{E(alt)}"{extra} decoding="async">'

def tile(name, alt, sizes, cls='pv-it'):
    return (f'<button type="button" class="{cls}" data-full="{IMG}{name}.webp" data-alt="{E(alt)}" aria-label="Open image: {E(alt)}">'
            + img(name, alt, sizes) + '</button>')

A = {
 'practitioners': 'Building Balance poster: a grid of smiling healthcare practitioners around a blue circle with the AIB logo and the Building Balance headline',
 'patients': 'Building Balance poster: a grid of smiling older adults around a blue circle reading Building Balance, Transforming Lives with Balanced Solutions',
 'phone': 'The American Institute of Balance LinkedIn page on a phone, with the Building Balance carousel cover as its latest post',
 'cover': 'Carousel cover: Building Balance, Audiovestibular Symptoms Related to Migraine, 5 Facts, in white and orange on AIB blue',
 '1': 'Carousel fact 1: migraine is a common neurological disorder that can cause dizziness, vertigo and hearing problems',
 '2': 'Carousel fact 2: the term vestibular migraine is now widely accepted to describe migraine related dizziness and vertigo',
 '3': 'Carousel fact 3: vestibular migraine is more common in women than men, and it often starts in early adulthood',
 '4': 'Carousel fact 4: the symptoms of vestibular migraine vary from person to person and typically last for hours or days',
 '5': 'Carousel fact 5: there is no cure for vestibular migraine, but there are treatments that can help relieve symptoms',
 'hero2': 'A smiling therapist in green scrubs guides an older man through a balance exercise, his arm resting on hers',
 'es1': 'Empowering Stability poster: a therapist helps a patient stretch, under the AIB logo and the line about 31 years of specialized service',
 'es2': 'Empowering Stability poster: a smiling older woman under the AIB logo, with the gold standard in balance therapy message',
 'tp': 'Testimonial card on AIB blue, quoting Anna, a patient, on her recovery after a rehabilitation program tailored to her',
 'tt': 'Testimonial card on AIB blue, quoting Tammy, a practitioner, on how AIB training will help her care for patients',
 'reel': 'An Instagram reel on a phone: an older man with glasses mid conversation, captioned Magic Thing',
}

SECTIONS = [('challenge', 'Challenge'), ('strategy', 'Strategy'), ('brand', 'Brand'), ('building-balance', 'Building Balance'),
            ('empowering-stability', 'Empowering Stability'), ('rollout', 'Rollout'), ('credits', 'Credits')]
chips = ''.join(f'<a href="#{k}">{E(t)}</a>' for k, t in SECTIONS)

PALETTE = [  # (role, hex, rgb, source)
 ('Primary blue', '#104993', '16, 73, 147', 'Exact value from the vector logo'),
 ('Accent orange', '#FC814A', '252, 129, 74', 'Sampled from the carousel artwork'),
 ('Accent cyan', '#01A7E1', '1, 167, 225', 'Sampled from the carousel artwork'),
 ('Pattern navy', '#0B3E7E', '11, 62, 126', 'Sampled from the wave pattern on blue'),
 ('Pattern gray', '#E5E8ED', '229, 232, 237', 'Sampled from the wave pattern on white'),
 ('White', '#FFFFFF', '255, 255, 255', 'Sampled from the carousel artwork'),
]
swatches = ''.join(f'<li><span class="aib-sw" style="background:{h}"></span><b>{E(n)}</b><code>{h}</code><small>RGB {r}</small><small class="aib-src">{E(src)}</small></li>' for n, h, r, src in PALETTE)

TYPE = [  # (image, use, typeface, alt, frame color taken from the image's own edge, padded)
 ('aib-brand-type-headline', 'Campaign headlines and subheads', 'Montserrat ExtraBold Italic and Bold Italic', 'Type specimen: Building Balance in a bold italic geometric sans in white, over Audiovestibular Symptoms Related to Migraine in orange italic, on AIB blue', '#104893', True),
 ('aib-brand-type-body', 'Body copy and facts, with key words in cyan', 'Montserrat Medium Italic', 'Type specimen: a carousel fact set in a medium italic sans in AIB blue, with the words vestibular migraine highlighted in cyan', '#FFFFFF', True),
 ('aib-brand-type-caps', 'Poster headlines in caps', 'Montserrat ExtraBold, body in Montserrat Medium', 'Type specimen: EMPOWERING STABILITY in heavy blue capitals over a short line of body copy, on a pale photo wash', '#D8E1EC', False),
 ('aib-brand-type-quote', 'Testimonial quotes', 'Merriweather Light Italic', 'Type specimen: a patient testimonial set in a light italic serif in white, on blue', '#2A5592', False),
]
specimens = ''.join(f'<figure class="aib-spec{" aib-pad" if pad else ""}" style="--sbg:{bg}">{tile(n, a, "(max-width:760px) 92vw, 46vw")}<figcaption><b>{E(u)}</b><span>{E(t)}</span></figcaption></figure>' for n, u, t, a, bg, pad in TYPE)
faces = (
 '<div class="aib-faces">'
 '<div class="aib-face aib-face-m"><span class="aib-aa" aria-hidden="true">Aa</span><div><b>Montserrat</b>'
 '<p class="aib-face-s1">Building Balance</p><p class="aib-face-s2">Audiovestibular symptoms related to migraine</p>'
 '<small>Geometric sans. ExtraBold and Bold Italic for headlines, Medium Italic for body copy, ExtraBold caps on posters.</small></div></div>'
 '<div class="aib-face aib-face-s"><span class="aib-aa" aria-hidden="true">Aa</span><div><b>Merriweather</b>'
 '<p class="aib-face-s3">Finding the American Institute of Balance was a turning point.</p>'
 '<small>Serif. Light Italic for testimonial quotes.</small></div></div>'
 '</div>')

ELEMENTS = [  # (image, caption, alt)
 ('aib-brand-waves', 'Wave line pattern', 'Design element: rows of thin gray wave lines on white, the pattern behind the carousel copy'),
 ('aib-brand-rule', 'Fact slide layout: copy, number, rule and logo', 'Design element: the lower part of a blue carousel slide, with a fact in white and orange italic, a large italic number 1, a thin white rule and the reversed AIB logo'),
 ('aib-brand-circle', 'Blue circle badge over a portrait grid', 'Design element: a solid blue circle holding the AIB logo and the Building Balance headline, set over a grid of smiling older adults'),
 ('aib-brand-portraits', 'Photography: bright, smiling portraits', 'Photography style: two smiling healthcare practitioners in lab coats and scrubs, shot in bright clinical settings'),
 ('aib-brand-duotone', 'Photography: soft blue wash', 'Photography style: a smiling older woman under a soft, pale blue wash'),
]
elements = ''.join(f'<figure class="aib-el">{tile(n, a, "(max-width:640px) 92vw, (max-width:1100px) 46vw, 340px")}<figcaption>{E(c)}</figcaption></figure>' for n, c, a in ELEMENTS)

carousel = ''.join(tile('aib-carousel-' + k, A[k], '(max-width:640px) 46vw, (max-width:1100px) 30vw, 260px', 'pv-it aib-sq') for k in ['cover', '1', '2', '3', '4', '5'])

desc = ('American Institute of Balance case study by Tim Imbordino: brand strategy and two campaign platforms, '
        'Building Balance and Empowering Stability, to position a 31-year leader in balance care.')
og_alt = 'A grid of smiling healthcare practitioners for the AIB Building Balance campaign'

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>American Institute of Balance Case Study | Tim Imbordino, Creative Director</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0D1015">
<link rel="canonical" href="https://design.timimbo.com/design/aib/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="TIMIMBO">
<meta property="og:url" content="https://design.timimbo.com/design/aib/">
<meta property="og:title" content="American Institute of Balance | TIMIMBO">
<meta property="og:description" content="Brand strategy and two campaign platforms to position a 31-year leader in balance care.">
<meta property="og:image" content="https://design.timimbo.com/images/og-aib.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{og_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="American Institute of Balance | TIMIMBO">
<meta name="twitter:description" content="Brand strategy and two campaign platforms to position a 31-year leader in balance care.">
<meta name="twitter:image" content="https://design.timimbo.com/images/og-aib.jpg">
<meta name="twitter:image:alt" content="{og_alt}">
<link rel="icon" href="../../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../../favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../../apple-touch-icon.png">
<link rel="preload" as="image" href="{IMG}aib-hero-grid.webp" imagesrcset="{IMG}aib-hero-grid-800.webp 800w, {IMG}aib-hero-grid.webp 2400w" imagesizes="100vw">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Merriweather:ital,wght@1,300&family=Montserrat:ital,wght@0,800;1,500;1,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../styles.css?v={V}">
<link rel="stylesheet" href="aib.css?v={AV}">
<script src="../../motion.js?v={V}" defer></script>
<script src="../../pv.js?v={V}" defer></script>
<script src="aib.js?v={AV}" defer></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',region:['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE', 'IS', 'LI', 'NO', 'GB', 'CH'],wait_for_update:500}});gtag('consent','default',{{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});try{{var c=localStorage.getItem('tm-consent');if(c)gtag('consent','update',{{analytics_storage:c}});}}catch(e){{}}gtag('js',new Date());gtag('config','G-W7M3JPSCNG');</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-W7M3JPSCNG"></script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TH9LW2V9"></script>
<script src="../../consent.js?v={V}" defer></script>
<meta name="keywords" content="Tim Imbordino, TIMIMBO, creative director, American Institute of Balance, AIB, healthcare brand strategy, campaign platform, vestibular rehabilitation marketing, LinkedIn carousel, social content, testimonial campaign, brand positioning">
<meta name="author" content="Tim Imbordino">
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"CreativeWork","name":"American Institute of Balance case study","url":"https://design.timimbo.com/design/aib/","description":"{desc}","author":{{"@id":"https://design.timimbo.com/#tim"}},"creator":{{"@type":"Person","@id":"https://design.timimbo.com/#tim","name":"Tim Imbordino"}},"isPartOf":{{"@type":"WebSite","url":"https://design.timimbo.com/"}}}}]}}</script>
</head>
<body class="ui-inter pv-page aibv">
<a class="skip" href="#main">Skip to content</a>
<div class="aib-progress" aria-hidden="true"><span></span></div>

<nav class="nav" aria-label="Main"><div class="wrap">
<a class="logo" href="https://timimbo.com" target="_top"><img src="../../images/logo-timimbo-white.png" width="266" height="68" alt="timimbo creative"></a>
<div class="links">
<a href="../../">Product</a>
<a class="on" href="../" aria-current="page">Design</a>
<a href="../../photo-video/">Photo + Video</a>
<a href="mailto:heytim@timimbo.com">Contact</a>
</div>
</div></nav>

<main id="main">
<header class="aib-hero">
<div class="wrap">
<p class="aib-crumb"><a href="../">Design</a> <span aria-hidden="true">/</span> Case study</p>
<img class="aib-logo" src="{IMG}aib-logo.png" width="{DIMS['aib-logo'][0]}" height="{DIMS['aib-logo'][1]}" alt="American Institute of Balance logo">
<h1>American Institute of Balance</h1>
<p class="aib-pos">A brand strategy and two campaign platforms to show that a 31-year leader in balance care is, in its own words, kind of a big deal.</p>
<dl class="aib-meta">
<div><dt>Client</dt><dd>American Institute of Balance (AIB)</dd></div>
<div><dt>My role</dt><dd>Creative Strategy, Creative Direction</dd></div>
<div><dt>Disciplines</dt><dd>Brand strategy, campaign concepts, social content</dd></div>
</dl>
</div>
<div class="aib-hero-img">{img('aib-hero-grid', 'A grid of smiling healthcare practitioners in lab coats and scrubs, the faces of the Building Balance campaign', '100vw', lazy=False, prio=True)}</div>
</header>

<nav class="pv-bar aib-bar" aria-label="Sections"><div class="wrap"><div class="pv-chips">{chips}</div></div></nav>

<section class="aib-glance" aria-labelledby="glance-h"><div class="wrap">
<p class="eb">At a glance</p>
<h2 class="vh" id="glance-h">AIB at a glance</h2>
<ul class="aib-stats">
<li><b>31</b><span>years in balance and neurodiagnostic care</span></li>
<li><b>150</b><span>clinics under OtoLab-NeuroLab partnerships</span></li>
<li><b>39</b><span>states, plus AIB-INDIA abroad</span></li>
<li><b>10,000+</b><span>therapists and athletic trainers certified</span></li>
</ul>
<p class="aib-note">AIB's own numbers, from the brief. I made them the proof points of the campaign.</p>
</div></section>

<section class="pv-ch aib-sec" id="challenge" aria-labelledby="challenge-h"><div class="wrap aib-two">
<div><p class="eb">01 · The challenge</p><h2 id="challenge-h">Turn deep expertise into recognized leadership.</h2></div>
<div class="aib-copy">
<p><strong>AIB had the credentials. It needed the reputation to match.</strong></p>
<p>The brief was to position AIB as a trusted industry leader with a global footprint in vestibular rehabilitation and concussion management.</p>
<p>The business goals: increase brand awareness, grow the audience and generate revenue.</p>
</div>
</div></section>

<section class="pv-ch aib-sec aib-alt" id="strategy" aria-labelledby="strategy-h"><div class="wrap">
<p class="eb">02 · Insight and strategy</p>
<h2 id="strategy-h">Four messages, one confident voice.</h2>
<p class="aib-lead"><strong>Lead with proof, then claim the position.</strong> I framed the story around four key messages, each backed by a fact AIB already owned.</p>
<ol class="aib-pillars">
<li><h3>Establish authority</h3><p>31 years in balance and neurodiagnostic specialties, and 150 clinics in 39 states.</p></li>
<li><h3>Show global reach</h3><p>The AIB-INDIA partnership takes AIB's influence beyond the United States.</p></li>
<li><h3>Prove training and research</h3><p>Over 10,000 physical and occupational therapists and athletic trainers certified.</p></li>
<li><h3>Own the position</h3><p>Say AIB is "kind of a big deal", in a tone of confidence, authority and credibility.</p></li>
</ol>
</div></section>

<section class="pv-ch aib-sec" id="brand" data-brand="Brand identity" aria-labelledby="brand-h"><div class="wrap">
<p class="eb">03 · Brand identity</p>
<div class="aib-two aib-intro">
<h2 id="brand-h">One kit behind every piece.</h2>
<div class="aib-copy">
<p><strong>AIB blue leads. Orange and cyan point the way.</strong></p>
<p>Both campaigns draw from the same small system: the AIB logo and its blue, two accent colors for emphasis, a quiet wave line pattern, and bright, human photography.</p>
<p>Everything below is taken from the campaign artwork in the deck.</p>
</div>
</div>
<div class="pv-gal aib-gal aib-brand">
<h3 class="aib-h3">Logo</h3>
<div class="aib-logos">
<figure><div class="aib-lg aib-lg-w"><img src="{IMG}aib-logo-primary.svg" width="422" height="177" alt="American Institute of Balance primary logo in AIB blue on white: a bold B with a running figure, beside the stacked name" loading="lazy"></div><figcaption>Primary, AIB blue on white</figcaption></figure>
<figure><div class="aib-lg aib-lg-b"><img src="{IMG}aib-logo-reversed.svg" width="422" height="177" alt="American Institute of Balance logo reversed out in white on AIB blue" loading="lazy"></div><figcaption>Reversed, white on AIB blue, as on the carousel and posters</figcaption></figure>
</div>
<h3 class="aib-h3">Color</h3>
<ul class="aib-pal">{swatches}</ul>
<p class="aib-cap">The deck lists no color values. The blue is the logo's own vector fill; the others are sampled from the campaign artwork.</p>
<h3 class="aib-h3">Typography</h3>
{faces}
<div class="aib-specs">{specimens}</div>
<p class="aib-cap">Two families carry the campaigns. The crops above show each one as it appears in the artwork.</p>
<h3 class="aib-h3">Design elements</h3>
<div class="aib-els">{elements}</div>
</div>
</div></section>

<section class="pv-ch aib-sec" id="building-balance" data-brand="Building Balance" aria-labelledby="bb-h"><div class="wrap">
<p class="eb">04 · Campaign platform one</p>
<div class="aib-two aib-intro">
<h2 id="bb-h">Building Balance</h2>
<div class="aib-copy">
<p><strong>Teach how balance works, and AIB's value follows.</strong></p>
<p>An educational series on the intricacies of balance and why it matters for overall health. It blends scientific findings with practical information, so viewers see what AIB offers.</p>
<blockquote class="aib-msg"><span>Brand message</span>With a global reach and local impact, we're transforming lives with balanced solutions.</blockquote>
</div>
</div>
<div class="pv-gal aib-gal">
<div class="aib-row aib-posters">
{tile('aib-building-balance-practitioners', A['practitioners'], '(max-width:640px) 92vw, 45vw')}
{tile('aib-building-balance-patients', A['patients'], '(max-width:640px) 92vw, 45vw')}
</div>
<p class="aib-cap">Two key visuals, one for the professionals AIB trains and one for the patients they treat.</p>
<div class="aib-social">
<div class="aib-phone"><button type="button" class="pv-it" data-full="{ASSET}aib-phone-mockup.webp" data-alt="{E(A['phone'])}" aria-label="Open image: {E(A['phone'])}"><img src="{ASSET}aib-phone-mockup-634.webp" srcset="{ASSET}aib-phone-mockup-634.webp 634w, {ASSET}aib-phone-mockup.webp 1268w" sizes="(max-width:760px) 260px, 300px" width="634" height="1000" alt="{E(A['phone'])}" loading="lazy" decoding="async"></button></div>
<div class="aib-car">{carousel}</div>
</div>
<p class="aib-cap">A 5 Facts LinkedIn carousel on audiovestibular symptoms related to migraine. The post caption drives to the full study.</p>
</div>
</div></section>

<figure class="aib-moment">{img('aib-empowering-stability-hero', A['hero2'], '100vw')}
<figcaption class="wrap">Empowering Stability: growth and progress that happen consistently, for a business or a patient.</figcaption></figure>

<section class="pv-ch aib-sec" id="empowering-stability" data-brand="Empowering Stability" aria-labelledby="es-h"><div class="wrap">
<p class="eb">05 · Campaign platform two</p>
<div class="aib-two aib-intro">
<h2 id="es-h">Empowering Stability</h2>
<div class="aib-copy">
<p><strong>Let patients and practitioners make the case.</strong></p>
<p>Testimonials and success stories, featured in a dedicated section of the AIB website and across social media and trade events. The goal: affirm AIB as a trusted leader in the ENT, practitioner and neurology fields.</p>
<blockquote class="aib-msg"><span>Brand message</span>AIB sets the gold standard in balance therapy.</blockquote>
</div>
</div>
<div class="pv-gal aib-gal">
<div class="aib-row aib-posters">
{tile('aib-empowering-stability-poster-1', A['es1'], '(max-width:640px) 92vw, 45vw')}
{tile('aib-empowering-stability-poster-2', A['es2'], '(max-width:640px) 92vw, 45vw')}
</div>
<p class="aib-cap">Key visuals lead with 31 years of specialized service.</p>
<div class="aib-social aib-social-2">
<div class="aib-tcards">
{tile('aib-testimonial-patient', A['tp'], '(max-width:640px) 92vw, 440px')}
{tile('aib-testimonial-practitioner', A['tt'], '(max-width:640px) 92vw, 440px')}
</div>
<div class="aib-phone">{tile('aib-reel-phone', A['reel'], '(max-width:640px) 70vw, 300px')}</div>
</div>
<p class="aib-cap">Testimonial card concepts for patients and practitioners, and short form video for social.</p>
</div>
</div></section>

<section class="pv-ch aib-sec aib-alt" id="rollout" aria-labelledby="rollout-h"><div class="wrap">
<p class="eb">06 · Rollout</p>
<h2 id="rollout-h">Built to run across content, channels and partners.</h2>
<div class="aib-plan">
<div>
<h3>Content creation and distribution</h3>
<ul>
<li>Educational content that showcases AIB's curriculum, research and publications.</li>
<li>Short form videos on the needs and challenges of ENTs, neurologists and other professionals.</li>
<li>Distribution across social media, email newsletters, webinars and podcasts.</li>
<li>Search optimization for visibility and organic reach.</li>
<li>A clear message: AIB's resources make ENTs and neurologists better at what they do, for their patients and practices.</li>
</ul>
</div>
<div>
<h3>Collaborations and partnerships</h3>
<ul>
<li>Partner with influential medical professionals, associations and academic institutions to add credibility and reach.</li>
<li>Co-create educational content and webinars with them, and show up together at industry events.</li>
</ul>
</div>
</div>
</div></section>

<section class="pv-ch aib-sec" id="credits" aria-labelledby="credits-h"><div class="wrap">
<p class="eb">07 · Credits</p>
<h2 id="credits-h" class="vh">Credits</h2>
<dl class="aib-credits">
<div><dt>My role</dt><dd>Creative Strategy and Creative Direction</dd></div>
</dl>
</div></section>

<section class="aib-next"><div class="wrap">
<p class="eb">Next</p>
<h2>Need a brand story that earns trust?</h2>
<div class="pv-end-row"><a class="btn" href="mailto:heytim@timimbo.com">Let's talk</a><a class="aib-link" href="../">Back to Design</a><a class="aib-link" href="../../">Product case studies</a></div>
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
out = os.path.join(ROOT, '..', 'site', 'design', 'aib', 'index.html')
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w').write(page)
print('wrote', out)
