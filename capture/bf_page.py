# Builds site/bannerfactory/index.html: the BannerFactory case study as a visual story.
# Light theme (white, accent #340D8D) in site/bannerfactory/bf.css, animations in bf.js.
# Assets in site/case-study/bannerfactory/. The niteZen sample boards come from capture/bf-boards.html.
# Run: python3 capture/bf_page.py
import os, json, html
ROOT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
V = '20261130c'   # asset version tag for bf.css and bf.js (bump when either changes)
SV = '20261130b'  # shared styles.css version (keep in step with the other pages)
A = '../case-study/bannerfactory/'

# Every size the app ships, with the app's own names.
SIZES = [('970x250', 'Billboard'), ('980x55', 'Panorama'), ('728x90', 'Leaderboard'), ('468x60', 'Banner'),
         ('414x125', 'Mobile leaderboard'), ('320x100', 'Large mobile banner'), ('320x50', 'Mobile banner'),
         ('300x50', 'Small mobile banner'), ('1080x1080', 'Social square'), ('336x280', 'Large rectangle'),
         ('300x250', 'Medium rectangle'), ('250x250', 'Square'), ('200x200', 'Small square'),
         ('300x600', 'Half page'), ('160x600', 'Wide skyscraper'), ('120x600', 'Skyscraper')]

# Step 3 illustration (stage 1000 x 520, banners at 0.55 scale): one banner fans out into ten sizes.
# Laid out to match Tim's own niteZen banners (Nov 2026 references: 970x250, 728x90, 300x600, 300x250);
# the other six sizes follow the same system. Every box is in the banner's real pixels, then written as %
# of the banner (and type as cqw), so the 0.55-scale drawing is exact.
# Type is Jost (400 headline, 700 button), the closest Google font to the template's Futura.
LOGO_AR, BADGE_AR, PROD_AR = 387.56 / 110.75, 144 / 77, 324 / 791
# Jost 400 metrics (measured in Chrome): cap height 0.74em; with line-height 1.1 the cap top sits 0.155em below
# the line box top. Widths in em for each headline line.
LH, CAP_OFF = 1.1, 0.155
WIDTH = {'Nighttime': 4.165, 'Magnesium Ritual': 7.465, 'Magnesium': 4.869, 'Ritual': 2.296,
         'Relax &': 3.181, 'Unwind': 3.181}
LONG, SHORT, THREE = ['Nighttime', 'Magnesium Ritual'], ['Relax &', 'Unwind'], ['Nighttime', 'Magnesium', 'Ritual']

def r(v): return round(v, 2)
def pic(x, y, w, ar, rot=0): return dict(x=x, y=y, w=w, h=w / ar, rot=rot)
def logo(x, y, w): return pic(x, y, w, LOGO_AR)
def badge(x, y, w): return pic(x, y, w, BADGE_AR)
def prod(x, y, w, rot=0): return pic(x, y, w, PROD_AR, rot)
def head(cx, cap, fs, lines):     # centred on cx, cap: the top of the first line's capitals
    w = max(WIDTH[l] for l in lines) * fs * 1.06
    return dict(x=cx - w / 2, y=cap - CAP_OFF * fs, w=w, h=LH * fs * len(lines), fs=fs, lines=lines)
SHOP_W = 5.805   # "SHOP NOW" in Jost 700, em
def cta(cx, y, w, h): return dict(x=cx - w / 2, y=y, w=w, h=h, fs=min(h * 0.54, w * 0.76 / SHOP_W))

SPECS = {
    # Tim's references
    '970x250': dict(logo=logo(36, 79, 240), head=head(499, 46, 54, LONG), cta=cta(499, 173, 137, 35),
                    prod=prod(727, 3, 128, 10), badge=badge(848, 161, 100)),
    '728x90': dict(logo=logo(32, 24, 155), head=head(350, 14, 36.2, LONG), cta=cta(646, 50, 103, 25),
                   prod=prod(508, -6, 72, 10), badge=badge(620, 5, 70)),
    '300x600': dict(logo=logo(40, 32, 220), head=head(150, 135, 32, LONG), cta=cta(150, 537, 130, 40),
                    prod=prod(91, 238, 118), badge=badge(222, 467, 62)),
    '300x250': dict(logo=logo(13, 15, 128), head=head(77, 78, 31.4, SHORT), cta=cta(77, 207, 110, 36),
                    prod=prod(142, 40, 160), badge=badge(27, 148, 100)),
    # the same system at the other sizes
    '250x250': dict(logo=logo(10, 15, 108), head=head(64, 70, 27, SHORT), cta=cta(64, 199, 96, 32),
                    prod=prod(122, 38, 135), badge=badge(22, 138, 84)),
    '200x200': dict(logo=logo(8, 12, 88), head=head(52, 56, 22, SHORT), cta=cta(52, 160, 80, 27),
                    prod=prod(100, 30, 108), badge=badge(19, 110, 66)),
    '160x600': dict(logo=logo(14, 30, 132), head=head(80, 100, 25, THREE), cta=cta(80, 532, 120, 38),
                    prod=prod(33, 215, 94), badge=badge(49, 468, 62)),
    '320x100': dict(logo=logo(8, 39, 74), head=head(142, 20, 14, LONG), cta=cta(142, 55, 80, 24),
                    prod=prod(204, -8, 50, 10), badge=badge(264, 37, 48)),
    '320x50': dict(logo=logo(6, 15, 70), head=head(128, 13, 13, LONG), cta=cta(281, 13, 66, 24),
                   prod=prod(190, -8, 38, 10), badge=None),
}
def scaled(spec, s):
    out = {}
    for k, e in spec.items():
        if e is None: out[k] = None; continue
        e = dict(e)
        for f in ('x', 'y', 'w', 'h', 'fs'):
            if f in e: e[f] *= s
        out[k] = e
    return out
SPECS['336x280'] = scaled(SPECS['300x250'], 1.12)   # 336x280 is 300x250 at 1.12x, exactly

STAGE = {'970x250': (0, 0), '728x90': (566, 0), '320x50': (566, 66), '320x100': (758, 66),
         '300x600': (0, 160), '160x600': (185, 160), '300x250': (293, 160), '336x280': (478, 160),
         '250x250': (683, 160), '200x200': (841, 160)}
def build(size):
    W, H = map(int, size.split('x'))
    spec = dict(SPECS[size])
    x, y = STAGE[size]
    spec['box'] = (x, y, W * 0.55, H * 0.55); spec['W'] = W; spec['H'] = H
    return spec
LAYOUT = {s: build(s) for s in STAGE}
MASTER = dict(build('300x250')); MASTER['box'] = (417, 181, 165, 137.5)

def el_style(kind, e, W, H):
    if e is None: return 'opacity:0'
    st = f"left:{r(e['x'] / W * 100)}%;top:{r(e['y'] / H * 100)}%;width:{r(e['w'] / W * 100)}%;height:{r(e['h'] / H * 100)}%"
    if 'fs' in e: st += f";--fs:{r(e['fs'] / W * 100)}"
    st += f";transform:rotate({e.get('rot', 0)}deg)" if kind == 'prod' else ''
    return st + ';opacity:1'

def box_style(b):
    x, y, w, h = b
    return f'left:{r(x / 10)}%;top:{r(y / 5.2)}%;width:{r(w / 10)}%;height:{r(h / 5.2)}%'   # stage is 1000 x 520

def mini(size, spec, i):
    w, h = size.split('x')
    W, H = spec['W'], spec['H']
    return f'''<div class="fan-b" data-size="{size}" style="{box_style(spec['box'])};--i:{i}" role="img" aria-label="Illustration: the banner laid out at {w} by {h}">
<div class="fan-in">
<img class="fe fe-logo" src="{A}logo-now-solutions-white.svg" alt="" style="{el_style('logo', spec['logo'], W, H)}">
<p class="fe fe-head" style="{el_style('head', spec['head'], W, H)}">{'<br>'.join(E(l) for l in spec['head']['lines'])}</p>
<img class="fe fe-prod" src="{A}product-nitezen.png" alt="" style="{el_style('prod', spec['prod'], W, H)}">
<img class="fe fe-badge" src="{A}badge-0.png" alt="" style="{el_style('badge', spec['badge'], W, H)}">
<span class="fe fe-cta" style="{el_style('cta', spec['cta'], W, H)}">Shop now</span>
</div>
<span class="fan-lbl">{w}×{h}</span>
</div>'''

def layout_json():
    out = {}
    for size, spec in list(LAYOUT.items()) + [('master', MASTER)]:
        W, H = spec['W'], spec['H']
        out[size] = {'box': box_style(spec['box'])}
        for k in ('logo', 'head', 'prod', 'badge', 'cta'):
            out[size][k] = el_style(k, spec[k], W, H)
    return json.dumps(out, separators=(',', ':'))

GROUPS = [('Wide', ['970x250', '980x55', '728x90', '468x60', '414x125', '320x100', '320x50', '300x50']),
          ('Square and rectangle', ['1080x1080', '336x280', '300x250', '250x250', '200x200']),
          ('Tall', ['300x600', '160x600', '120x600'])]
def size_grid():
    s = 0.28
    names = dict(SIZES)
    rows = []
    for title, sizes in GROUPS:
        cells = []
        for size in sizes:
            w, h = map(int, size.split('x'))
            cells.append(f'<li class="sz"><span class="sz-box" style="width:{round(w*s)}px;height:{round(h*s)}px" aria-hidden="true"></span><span class="sz-t"><b>{w}×{h}</b> {E(names[size])}</span></li>')
        rows.append(f'<div class="sz-grp"><p class="sz-g">{title} <span>{len(sizes)}</span></p>\n<ul class="bv-sz" aria-label="{title} sizes">\n' + '\n'.join(cells) + '\n</ul></div>')
    return '\n'.join(rows)

BOARDS = open(os.path.join(ROOT, 'bf-boards.html')).read()

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>BannerFactory case study | Tim Imbordino, Creative Director</title>
<meta name="description" content="BannerFactory: one upload in, 16 standard display banner sizes out, each laid out by rule. Designed by Tim Imbordino and built by Claude Code from his specs.">
<meta name="theme-color" content="#0D1015">
<link rel="canonical" href="https://design.timimbo.com/bannerfactory/">
<meta property="og:type" content="article">
<meta property="og:site_name" content="TIMIMBO">
<meta property="og:url" content="https://design.timimbo.com/bannerfactory/">
<meta property="og:title" content="BannerFactory case study | TIMIMBO">
<meta property="og:description" content="One upload in, every ad size out. Design system rules, encoded as software.">
<meta property="og:image" content="https://design.timimbo.com/images/og-bannerfactory.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="BannerFactory case study: the editor showing a full set of sample banners">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="BannerFactory case study | TIMIMBO">
<meta name="twitter:description" content="One upload in, every ad size out. Design system rules, encoded as software.">
<meta name="twitter:image" content="https://design.timimbo.com/images/og-bannerfactory.jpg">
<meta name="twitter:image:alt" content="BannerFactory case study: the editor showing a full set of sample banners">
<link rel="icon" href="../favicon.svg" type="image/svg+xml">
<link rel="icon" href="../favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="../apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Jost:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css?v={SV}">
<link rel="stylesheet" href="bf.css?v={V}">
<script src="bf.js?v={V}" defer></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('consent','default',{{analytics_storage:'denied',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',region:['AT', 'BE', 'BG', 'HR', 'CY', 'CZ', 'DK', 'EE', 'FI', 'FR', 'DE', 'GR', 'HU', 'IE', 'IT', 'LV', 'LT', 'LU', 'MT', 'NL', 'PL', 'PT', 'RO', 'SK', 'SI', 'ES', 'SE', 'IS', 'LI', 'NO', 'GB', 'CH'],wait_for_update:500}});gtag('consent','default',{{analytics_storage:'granted',ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied'}});try{{var c=localStorage.getItem('tm-consent');if(c)gtag('consent','update',{{analytics_storage:c}});}}catch(e){{}}gtag('js',new Date());gtag('config','G-W7M3JPSCNG');</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-W7M3JPSCNG"></script>
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-TH9LW2V9"></script>
<script src="../consent.js?v=20261130a" defer></script>
<meta name="keywords" content="Tim Imbordino, TIMIMBO, creative director, art director, display banner automation, Amazon DSP banners, creative tooling, design systems, ad creative production, Claude Code">
<meta name="author" content="Tim Imbordino">
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"CreativeWork","name":"BannerFactory","url":"https://design.timimbo.com/bannerfactory/","description":"BannerFactory: one upload in, 16 standard display banner sizes out, each laid out by rule. Designed by Tim Imbordino and built by Claude Code from his specs.","author":{{"@id":"https://design.timimbo.com/#tim"}},"creator":{{"@type":"Person","@id":"https://design.timimbo.com/#tim","name":"Tim Imbordino"}},"isPartOf":{{"@type":"WebSite","url":"https://design.timimbo.com/"}}}}]}}</script>
</head>
<body class="ui-inter bf bfv">
<a class="skip" href="#main">Skip to content</a>

<nav class="nav" aria-label="Main"><div class="wrap">
<a class="logo" href="https://timimbo.com" target="_top"><img src="../images/logo-timimbo-white.png" width="266" height="68" alt="timimbo creative"></a>
<div class="links">
<a class="on" href="../">Product</a>
<a href="../design/">Design</a>
<a href="../photo-video/">Photo + Video</a>
<a href="mailto:heytim@timimbo.com">Contact</a>
</div>
</div></nav>

<main id="main">

<header class="bv-hero">
<div class="wrap">
<p class="bv-eb">Case study 02 · Product design + AI</p>
<h1>BannerFactory</h1>
<p class="bv-sub">One upload in. Every ad size out.</p>
</div>
<div class="wrap">
<figure class="bv-browser">
<div class="bv-chrome" aria-hidden="true"><i></i><i></i><i></i><span>BannerFactory</span></div>
<img src="{A}hero-editor-1200.jpg" srcset="{A}hero-editor-800.jpg 800w, {A}hero-editor-1200.jpg 1200w, {A}hero-editor.jpg 2000w" sizes="(max-width:1200px) 92vw, 1120px" width="2000" height="1250" alt="The BannerFactory editor: the headline Relax and Unwind typed once on the left, and the niteZen banner already laid out in every size on the right">
</figure>
</div>
</header>

<section class="bv-psr" aria-label="Problem, solution and result"><div class="wrap">
<div class="bv-psr-i"><p class="bv-k">Problem</p><p>Every campaign meant rebuilding the same banner fifteen times, by hand.</p></div>
<div class="bv-psr-i"><p class="bv-k">Solution</p><p>I turned my Figma banner system into software that lays out every size by rule.</p></div>
<div class="bv-psr-i"><p class="bv-k">Result</p><p>Production went from a two-week turnaround to one business day.</p></div>
</div></section>

<section class="bv-how" aria-labelledby="how-h"><div class="wrap">
<p class="bv-eb">How it works</p>
<h2 id="how-h" class="bv-h2">Three steps, every size.</h2>

<ol class="bv-steps">
<li class="bv-step" data-step="upload">
<div class="bv-step-t"><span class="bv-n" aria-hidden="true">1</span><h3><span class="vh">Step 1: </span>Upload the assets</h3><p>Drop in the product shot, logo and badges once.</p></div>
<div class="bv-step-v">
<div class="up-zone" role="img" aria-label="Animation: the niteZen product image drops into the upload area and is accepted">
<img class="up-prod" src="{A}product-nitezen.png" alt="">
<span class="up-hint"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 16V4m0 0l-5 5m5-5l5 5M4 20h16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Drop product image</span>
<span class="up-chip"><svg width="14" height="14" viewBox="0 0 20 20" aria-hidden="true"><path d="M4 10.5l4 4 8-9" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>nitezen-product.png</span>
</div>
</div>
</li>
<li class="bv-step" data-step="type">
<div class="bv-step-t"><span class="bv-n" aria-hidden="true">2</span><h3><span class="vh">Step 2: </span>Type the message</h3><p>Write the headline and tagline in one place.</p></div>
<div class="bv-step-v">
<div class="ty-form" role="img" aria-label="Animation: the headline Nighttime Magnesium Ritual and the tagline Body cream with melatonin and lavender type into two input fields">
<div class="ty-f"><span class="ty-l">Headline</span><span class="ty-in"><span class="ty-txt" data-text="Nighttime Magnesium Ritual">Nighttime Magnesium Ritual</span><i class="ty-caret"></i></span></div>
<div class="ty-f"><span class="ty-l">Tagline</span><span class="ty-in"><span class="ty-txt" data-text="Body cream with melatonin &amp; lavender">Body cream with melatonin &amp; lavender</span><i class="ty-caret"></i></span></div>
</div>
</div>
</li>
<li class="bv-step bv-step-wide" data-step="fan">
<div class="bv-step-t"><span class="bv-n" aria-hidden="true">3</span><h3><span class="vh">Step 3: </span>Every size, laid out</h3><p>Product, headline, logo and badge move into place in each size.</p></div>
<div class="bv-step-v">
<div class="fan-stage" data-layout='{layout_json()}'>
{chr(10).join(mini(s, spec, i) for i, (s, spec) in enumerate(LAYOUT.items()))}
</div>
<p class="bv-note">Illustration of the layout rules. Real output from the app is below.</p>
</div>
</li>
</ol>
</div></section>

<section class="bv-data" aria-labelledby="data-h"><div class="wrap">
<p class="bv-eb">By the numbers</p>
<h2 id="data-h" class="bv-h2">What changed.</h2>
<ul class="bv-stats">
<li class="bv-stat"><p class="bv-num" aria-hidden="true"><span data-count="16">16</span></p><p class="bv-lab" aria-hidden="true">ad sizes from one upload</p><span class="vh">16 ad sizes from one upload</span></li>
<li class="bv-stat"><p class="bv-num" aria-hidden="true"><span data-count="1">1</span> <small>day</small></p><p class="bv-lab" aria-hidden="true">to produce a 10-banner set, down from two weeks, all formatted and compliant for the Amazon platform</p><span class="vh">1 day to produce a 10-banner set, down from two weeks, all formatted and compliant for the Amazon platform</span></li>
<li class="bv-stat"><p class="bv-num" aria-hidden="true"><span data-count="3">3</span></p><p class="bv-lab" aria-hidden="true">layout plans: wide, tall and square</p><span class="vh">3 layout plans: wide, tall and square</span></li>
<li class="bv-stat"><p class="bv-num" aria-hidden="true"><span data-count="50">50</span> <small>KB</small></p><p class="bv-lab" aria-hidden="true">file size target, checked before export</p><span class="vh">50 kilobyte file size target, checked before export</span></li>
</ul>

<figure class="bv-ba">
<figcaption class="bv-ba-t">Time to produce a 10-banner set</figcaption>
<div class="bv-bar-row"><span class="bv-bar-k">By hand</span><span class="bv-bar"><span class="bv-fill is-manual" style="--w:100%"></span></span><span class="bv-bar-v">2 weeks</span></div>
<div class="bv-bar-row"><span class="bv-bar-k">BannerFactory</span><span class="bv-bar"><span class="bv-fill is-bf" style="--w:10%"></span></span><span class="bv-bar-v">1 day</span></div>
<p class="vh">By hand, about two weeks, or ten business days. With BannerFactory, one business day.</p>
</figure>

<div class="bv-sizes">
<h3 class="bv-h3">All 16 sizes, drawn to scale</h3>
{size_grid()}
</div>
</div></section>

<section class="bv-out" aria-labelledby="out-h"><div class="wrap">
<p class="bv-eb">Real output</p>
<h2 id="out-h" class="bv-h2">One template, every placement.</h2>
{BOARDS}
</div></section>

<section class="bv-uth"><div class="wrap">
<details class="bv-det">
<summary><span>Under the hood</span><svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><path d="M5 7.5l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></summary>
<div class="bv-det-in">
<dl class="bv-dl">
<div><dt>Role</dt><dd>Product designer, product owner</dd></div>
<div><dt>Stack</dt><dd>Next.js, TypeScript, Tailwind, Konva</dd></div>
<div><dt>Built with</dt><dd>Claude Code, from my specs</dd></div>
<div><dt>Output</dt><dd>16 standard ad sizes per upload</dd></div>
</dl>
<h3 class="bv-h3">How it gets built</h3>
<ol class="bv-loop"><li>I write the spec</li><li>Claude Code builds it on a branch</li><li>I review a working preview</li><li>Only then does it merge</li></ol>
<blockquote class="bv-q"><p>"No generic stretching. Each size gets one of three zone plans by aspect ratio. Text auto-shrinks per banner: the renderer walks the font size down until the wrapped copy fits its bounding box, and ellipsizes at the floor size instead of clipping."</p><cite>From the project docs</cite></blockquote>
<h3 class="bv-h3">What's next</h3>
<p class="bv-p">A brand admin portal, a shared team library, a partner portal, and a white label version for lean CPG teams. Further out: learn from ad performance data and recommend which creative to run.</p>
</div>
</details>
</div></section>

<section class="sec end"><div class="wrap next">
<div>
<p class="eb dim">Previous case study</p>
<a class="big" href="../muscle-memory/">← Muscle Memory</a>
</div>
<a class="btn" href="mailto:heytim@timimbo.com">Let's talk</a>
</div></section>
</main>

<footer><div class="wrap">
<span>© TIMIMBO LLC</span>
<span class="fl" style="display:flex;flex-wrap:wrap;align-items:center;gap:0 20px"><a href="https://www.linkedin.com/in/timimbo" rel="me noopener" target="_blank">LinkedIn</a><a href="https://www.instagram.com/tim.takes.pictures/" rel="me noopener" target="_blank">Instagram</a><a href="mailto:heytim@timimbo.com">heytim@timimbo.com</a></span>
</div></footer>
</body>
</html>
'''
out = os.path.join(ROOT, '..', 'site', 'bannerfactory', 'index.html')
open(out, 'w').write(page)
print('wrote', out)
