# Builds site/bannerfactory/index.html: the BannerFactory case study as a visual story.
# Light theme (white, accent #340D8D) in site/bannerfactory/bf.css, animations in bf.js.
# Assets in site/case-study/bannerfactory/. The niteZen sample boards come from capture/bf-boards.html.
# Run: python3 capture/bf_page.py
import os, json, html
ROOT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
V = '20261130a'   # asset version tag for bf.css and bf.js (bump when either changes)
SV = '20261130a'  # shared styles.css version (keep in step with the other pages)
A = '../case-study/bannerfactory/'

# Every size the app ships, with the app's own names.
SIZES = [('970x250', 'Billboard'), ('980x55', 'Panorama'), ('728x90', 'Leaderboard'), ('468x60', 'Banner'),
         ('414x125', 'Mobile leaderboard'), ('320x100', 'Large mobile banner'), ('320x50', 'Mobile banner'),
         ('300x50', 'Small mobile banner'), ('1080x1080', 'Social square'), ('336x280', 'Large rectangle'),
         ('300x250', 'Medium rectangle'), ('250x250', 'Square'), ('200x200', 'Small square'),
         ('300x600', 'Half page'), ('160x600', 'Wide skyscraper'), ('120x600', 'Skyscraper')]

# Step 3 illustration. Stage is 1000 x 500; each banner is drawn at 0.55 scale.
# Element boxes are % of the banner: logo (left, top, width), head (left, top, width, font in cqw),
# prod (left, top, height, centred?), badge (left, top, width), cta (left, top, width, font in cqw).
SQUARE = dict(logo=(8, 8, 40), head=(8, 36, 52, 8.5, 'left'), prod=(62, 6, 88, 0), badge=(8, 72, 17), cta=(31, 75, 30, 4.2))
LAYOUT = {
    '970x250': dict(box=(0, 0, 534, 138), logo=(4, 10, 20), head=(4, 38, 46, 5.2, 'left'), prod=(57, 4, 92, 0), badge=(84, 58, 9), cta=(4, 70, 14, 2.1)),
    '728x90': dict(box=(566, 0, 400, 50), logo=(3, 22, 15), head=(21, 26, 42, 3.6, 'left'), prod=(64, 4, 92, 0), badge=(75, 22, 6), cta=(84, 30, 13, 1.7)),
    '320x50': dict(box=(566, 66, 176, 28), logo=(3, 22, 22), head=(28, 26, 46, 5.2, 'left'), prod=(80, 4, 92, 0), badge=None, cta=None),
    '320x100': dict(box=(758, 66, 176, 55), logo=(4, 10, 28), head=(4, 46, 56, 6.4, 'left'), prod=(70, 4, 92, 0), badge=None, cta=None),
    '300x600': dict(box=(0, 160, 165, 330), logo=(15, 4, 70), head=(8, 15, 84, 11, 'center'), prod=(50, 31, 43, 1), badge=(36, 76, 28), cta=(18, 88, 64, 6)),
    '160x600': dict(box=(185, 160, 88, 330), logo=(10, 4, 80), head=(6, 15, 88, 13.5, 'center'), prod=(50, 31, 43, 1), badge=(30, 76, 40), cta=(12, 88, 76, 8)),
    '300x250': dict(box=(293, 160, 165, 138), **SQUARE),
    '336x280': dict(box=(478, 160, 185, 154), **SQUARE),
    '250x250': dict(box=(683, 160, 138, 138), **SQUARE),
    '200x200': dict(box=(841, 160, 110, 110), **SQUARE),
}
MASTER = dict(box=(417, 181, 165, 138), **SQUARE)

def pct(v): return f'{v}%'
def el_style(kind, spec):
    if spec is None: return 'opacity:0'
    if kind == 'logo' or kind == 'badge':
        l, t, w = spec; return f'left:{l}%;top:{t}%;width:{w}%'
    if kind == 'head':
        l, t, w, fs, al = spec; return f'left:{l}%;top:{t}%;width:{w}%;--fs:{fs};text-align:{al}'
    if kind == 'prod':
        l, t, h, c = spec; return f'left:{l}%;top:{t}%;height:{h}%;--tx:{-50 if c else 0}%'
    if kind == 'cta':
        l, t, w, fs = spec; return f'left:{l}%;top:{t}%;width:{w}%;--fs:{fs}'

def box_style(b):
    x, y, w, h = b
    return f'left:{x/10}%;top:{y/5}%;width:{w/10}%;height:{h/5}%'

def mini(size, spec, i):
    w, h = size.split('x')
    return f'''<div class="fan-b" data-size="{size}" style="{box_style(spec['box'])};--i:{i}" role="img" aria-label="Illustration: the banner laid out at {w} by {h}">
<img class="fe fe-logo" src="{A}logo-now-solutions-white.svg" alt="" style="{el_style('logo', spec['logo'])}">
<p class="fe fe-head" style="{el_style('head', spec['head'])}">Relax &amp; Unwind</p>
<img class="fe fe-prod" src="{A}product-nitezen.png" alt="" style="{el_style('prod', spec['prod'])}">
<img class="fe fe-badge" src="{A}badge-0.png" alt="" style="{el_style('badge', spec['badge'])}">
<span class="fe fe-cta" style="{el_style('cta', spec['cta'])}">Shop Now</span>
<span class="fan-lbl">{w}×{h}</span>
</div>'''

def layout_json():
    out = {}
    for size, spec in list(LAYOUT.items()) + [('master', MASTER)]:
        out[size] = {'box': box_style(spec['box'])}
        for k in ('logo', 'head', 'prod', 'badge', 'cta'):
            out[size][k] = el_style(k, spec[k])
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
<title>BannerFactory case study | Tim Imbordino, TIMIMBO</title>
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
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../styles.css?v={SV}">
<link rel="stylesheet" href="bf.css?v={V}">
<script src="bf.js?v={V}" defer></script>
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
<div class="ty-form" role="img" aria-label="Animation: the headline Relax and Unwind and the tagline Body cream with melatonin and lavender type into two input fields">
<div class="ty-f"><span class="ty-l">Headline</span><span class="ty-in"><span class="ty-txt" data-text="Relax &amp; Unwind">Relax &amp; Unwind</span><i class="ty-caret"></i></span></div>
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
<a href="mailto:heytim@timimbo.com">heytim@timimbo.com</a>
</div></footer>
</body>
</html>
'''
out = os.path.join(ROOT, '..', 'site', 'bannerfactory', 'index.html')
open(out, 'w').write(page)
print('wrote', out)
