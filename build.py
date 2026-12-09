from pathlib import Path

dist = Path(__file__).parent / 'dist'

nav = [
    ('about.html', 'Who we are'),
    ('story.html', 'Why we started'),
    ('benefits.html', 'Artist benefits'),
    ('pricing.html', 'Pricing'),
]

def button(label, href, mode=''):
    return f'<a class="action {mode}" href="{href}"><span>{label}</span><span aria-hidden="true">→</span></a>'

def mark():
    return '<a class="wordmark" href="index.html" aria-label="Gemumo home">gemumo<span>.</span></a>'

def links(active=''):
    return ''.join(f'<a href="{href}"{" aria-current=page" if href == active else ""}>{label}</a>' for href, label in nav)

def picture(name, alt='', cls=''):
    return f'<img class="{cls}" src="assets/{name}.webp" alt="{alt}" loading="lazy" decoding="async">'

def label(text):
    return f'<p class="label"><span aria-hidden="true"></span>{text}</p>'

def header(active, dark=False):
    theme = 'overlay' if dark else ''
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="header {theme}"><div class="header-inner">
{mark()}<nav class="desktop-nav" aria-label="Main navigation">{links(active)}<a class="nav-cta" href="priority.html">Get Priority</a></nav>
<details class="mobile-menu"><summary>Menu</summary><nav aria-label="Mobile navigation">{links(active)}<a class="nav-cta" href="priority.html">Get Priority</a></nav></details>
</div></header>'''

def footer():
    return f'''<footer class="footer"><div class="wrap">
<div class="footer-grid"><div>{label('Keep exploring')}{mark()}<p>An incubator for independent artists.<br>Powered by Genius Creative Brands.</p></div>
<nav aria-label="Footer navigation">{links()}</nav>
<div class="footer-action"><h2>Ready for your<br>next release?</h2>{button('Get Priority','priority.html','light')}</div></div>
<div class="footer-bottom"><small>© 2026 Gemumo</small><a href="#top">Back to top ↑</a></div>
</div></footer>'''

def page(path,title,description,content,hero=False):
    (dist/path).write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{description}">
<link rel="stylesheet" href="styles.css"></head>
<body id="top">{header(path, hero)}<main id="main">{content}</main>{footer()}</body></html>''',encoding='utf-8')

def pagelead(section, heading, intro, dark=False):
    return f'''<section class="page-lead {'dark' if dark else ''}"><div class="wrap split">
{label(section)}<div><h1>{heading}</h1><p class="lead">{intro}</p></div></div></section>'''

def next_step(section, heading, copy, target, name):
    return f'''<section class="callout"><div class="wrap split">{label(section)}
<div><h2>{heading}</h2><p class="lead">{copy}</p>{button(name,target)}</div></div></section>'''

benefits = [
    ('Production', 'Make the music.', 'Get support with songwriting, recording, production, mixing and mastering.', 'production'),
    ('Artist development', 'Develop your sound.', 'Find creative direction, mentorship and guidance for the next stage of your career.', 'development'),
    ('Releases & promotion', 'Get your music heard.', 'Plan your rollout, build visual content and get support with distribution and promotion.', 'release'),
]

def cards():
    return '<div class="cards">' + ''.join(f'''<article>
{picture(asset)}<p class="card-label">{topic}</p><h3>{title}</h3><p>{copy}</p>
</article>''' for topic,title,copy,asset in benefits) + '</div>'

home = f'''
<section class="hero" aria-labelledby="hero-title">
<picture class="hero-media"><source media="(max-width: 650px)" srcset="assets/hero-mobile.webp"><img src="assets/hero.webp" alt="" fetchpriority="high" width="1600" height="1067"></picture>
<div class="hero-inner">
{label('An incubator for independent artists')}
<h1 id="hero-title"><span>Build your</span><span>music career.</span></h1>
<p>Production, mentorship and release support for independent African artists.</p>
{button('Get Priority','priority.html','light')}
</div>
</section>
<section class="intro"><div class="wrap split">
{label('Who we are')}<div><h2>Built by musicians.<br>For musicians.</h2>
<p class="lead">Gemumo is an artist incubator by Genius Creative Brands. We bring creative services and career support together so independent artists can develop their sound, plan releases and build an audience.</p>
{button('About Gemumo','about.html','outline')}</div></div></section>
<section class="story"><div class="wrap story-grid">
<div class="story-image">{picture('development','A musician at work in a recording studio')}</div>
<div class="story-copy">{label('Why we started')}<h2>Talent needs access.</h2>
<p class="lead">Making music is one part of building a career. Finding studio time, trusted advice and a team to help with releases can be just as hard. We started Gemumo to bring that support within reach.</p>
{button('Read our story','story.html','outline')}</div></div></section>
<section class="benefits dark"><div class="wrap">
<div class="split">{label('How it benefits you')}<h2>Support at every<br>stage of your music.</h2></div>
{cards()}{button('Explore artist benefits','benefits.html','light')}</div></section>
<section class="pricing-preview"><div class="wrap">
<div class="split">{label('Pricing')}<div><h2>Find the right support.</h2><p class="lead">Tell us where you are in your music career and what you want to work on next.</p></div></div>
<div class="price-row"><span>Artist programmes</span><strong>Options for different stages</strong>{button('Explore pricing','pricing.html')}</div>
</div></section>'''

page('index.html','Gemumo — Artist incubator','Gemumo brings production, mentorship and release support together for independent African artists.',home,True)

page('about.html','Who we are — Gemumo','Meet Gemumo, the artist incubator by Genius Creative Brands.',
pagelead('Who we are','Built by musicians.<br>For musicians.','Gemumo is an artist incubator by Genius Creative Brands. Our team helps independent African artists make music, develop their careers and plan releases.') +
f'''<section class="interior"><div class="wrap story-grid">
<div class="story-image">{picture('production','Recording studio equipment during a production session')}</div><div class="story-copy">
{label('Who we work with')}<h2>Independent artists.</h2><p class="lead">You might be preparing your first release, looking for consistent studio support or building an audience around your next project. Gemumo brings together people and services that can help you take that next step.</p></div></div></section>''' +
next_step('Our story','Talent needs access.','See why we started Gemumo and what we want to make easier for independent artists.','story.html','Why we started'))

page('story.html','Why we started — Gemumo','Why Gemumo was started and how it supports independent African artists.',
pagelead('Why we started','Talent needs access.','Recording, visuals, promotion and release planning can demand more time, money and specialist support than an independent artist can assemble alone.',True) +
f'''<section class="interior"><div class="wrap split">
{label('Our approach')}<div><h2>Build a team around your music.</h2><p class="lead">We started Gemumo to give more artists access to coordinated support, from the first studio session through the release. The aim is to help you develop your craft and build a career on your own terms.</p>
{picture('development','A recording session in a music studio','detail-photo')}</div></div></section>''' +
next_step('Artist benefits','Work on what comes next.','Explore the services that can support your sound, your release and your audience.','benefits.html','Explore artist benefits'))

page('benefits.html','Artist benefits — Gemumo','Explore music production, artist development, and release and promotion support.',
pagelead('How it benefits you','Build your sound.<br>Find your audience.','From developing a song to planning the release, choose support around the work you want to do next.',True) +
f'''<section class="benefits dark"><div class="wrap">{cards()}</div></section>''' +
'''<section class="interior"><div class="wrap split"><p class="label"><span aria-hidden="true"></span>Frequently asked questions</p>
<div class="questions">
<details><summary>Who is Gemumo for?</summary><p>Independent African artists, from those preparing a first release to artists building on an existing catalogue.</p></details>
<details><summary>Do I keep ownership of my music?</summary><p>Under standard Gemumo participation, artists retain ownership of their masters. Any separate agreement covering rights, licensing or revenue share is discussed and agreed separately.</p></details>
<details><summary>How do I get started?</summary><p>Share your details through artist registration so the Gemumo team can learn what you are working on.</p></details>
</div></div></section>''' +
next_step('Get started','Tell us about your music.','Share what you’re making and the kind of support you’re looking for.','priority.html','Get Priority'))

page('pricing.html','Pricing — Gemumo','Explore Gemumo artist programme options and register your interest.',
pagelead('Pricing','Find the right support.','Gemumo’s artist programmes are designed around different stages of a music career.') +
f'''<section class="pricing-preview inner-price"><div class="wrap"><div class="price-row"><span>Artist programmes</span><strong>Pricing details coming soon</strong>{button('Get Priority','priority.html')}</div></div></section>''')

page('priority.html','Get Priority — Gemumo','Register your interest in Gemumo and tell us what you are working on.',
pagelead('Artist registration','Get Priority.','Tell us about your music, where you are in your career and the support you’re looking for.',True) +
f'''<section class="interior"><div class="wrap split">{label('Registration')}<div>
<h2>Share what you’re working on.</h2><p class="lead">Complete the artist registration form to share your details with the Gemumo team. The form opens in a new tab.</p>
<a class="action" href="https://tally.so/r/LDzk6z" target="_blank" rel="noopener"><span>Open artist registration</span><span aria-hidden="true">↗</span></a>
</div></div></section>''')
