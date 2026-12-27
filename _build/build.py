# Builds every page of the website:  python3 _build/build.py
# News entries are in _build/news.json, newest first.
import json, os, html, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://sellorganise.online/'
APP = 'https://app.sellorganise.online/'
DL = 'https://github.com/storeplexs-prog/sellorganise/releases/latest/download/'
ENQUIRY = 'https://asia-south1-sellorganise-6878f.cloudfunctions.net/enquiry'
NEWS = json.load(open(os.path.join(ROOT, '_build/news.json')))
# Product pages: file, menu name, title, line, search description, points, steps, questions
PRODUCTS = [
    ('order-management.html', 'Order management', 'Every order in one list',
     'Flipkart and Amazon orders arrive by themselves. Meesho and others come from their report files.',
     'Multi-channel order management software for Flipkart, Amazon and Meesho sellers: picklists, manifests, scheduled processing and scan and pack.',
     ['New, picked, ready to ship and dispatched stages', 'Upcoming orders kept apart from new ones', 'Picklists and courier manifest sheets', 'Filters by channel, SKU, courier and time left to dispatch', 'Flipkart orders processed on a schedule, with your PC off', 'Scan and pack that checks each item', 'Order search by order ID or tracking ID'],
     [('Connect', 'We help add your marketplace accounts.'), ('Process', 'Pick, print and pack from one list, or let a schedule do it for Flipkart.'), ('Hand over', 'Scan parcels and keep the manifest.')],
     [('Which platforms can it connect to?', 'Flipkart and Amazon by API. Meesho and others work through their files.'), ('Can orders be processed automatically?', 'Yes, for Flipkart: at set times, or each new order at once if you switch that on.'), ('Can I work from a phone?', 'Yes, with the Android app.')]),
    ('inventory.html', 'Inventory', 'One stock count for every SKU',
     'Link each channel SKU to one master SKU and every order takes from the same shelf.',
     'Inventory management for online sellers: master SKU linking, kits and bundles, shelf stock, stock logs and stock update to Amazon and Flipkart.',
     ['Master SKU linked to each channel SKU', 'Stock blocked for upcoming orders', 'Shelves, kits and bundles', 'Every change in a stock log', 'Low stock and buying plan', 'Stock update to Amazon and Flipkart listings', 'Daily Meesho inventory file'],
     [('Add products', 'Add them one by one or from Excel.'), ('Link channels', 'Upload listing files and match the SKUs.'), ('Sell', 'Stock moves with each order.')],
     [('What happens when an order is cancelled?', 'Before the label is downloaded, stock comes back. After that, it returns through Putaway.'), ('Do combo packs work?', 'Yes. A bundle shows how many can be made from its items.')]),
    ('label-sorter.html', 'Label sorter', 'Labels in the order you pack',
     'Drop the label PDFs and get files sorted by your SKU and courier.',
     'Shipping label sorter and cropper for Flipkart, Amazon and Meesho: sort by SKU and courier, crop to 3x5 or 4x6 and print your SKU on the label.',
     ['Flipkart, Amazon and Meesho labels', 'Platform detected automatically', 'Sorted by SKU, then courier', 'Cropped to 3x5 or 4x6', 'Your SKU printed on each label', 'Warning before printing a label twice'],
     [('Drop', 'Add the PDF files.'), ('Sort', 'The app groups and crops them.'), ('Print', 'Print and pack in the same order.')],
     [('How long are saved labels kept?', 'Amazon labels 30 days, others 60 days.'), ('Are multi-item orders separated?', 'Yes, they go into their own file.')]),
    ('returns.html', 'Returns and claims', 'No return goes missing',
     'Receive each parcel by scanning it, note its condition and keep claims in view.',
     'Returns and RTO management for marketplace sellers: scan to receive, mark damage, putaway lists and claim tracking.',
     ['Customer returns and RTO in one place', 'Scan to receive', 'Good or damaged, per piece', 'Putaway lists with shelf choice', 'Claim status, and Flipkart claim start', 'Overdue returns highlighted'],
     [('Scan', 'Scan the parcel as it arrives.'), ('Check', 'Mark it good or damaged.'), ('Put back or claim', 'Return good pieces to stock, or raise a claim.')],
     [('Do damaged pieces count as stock?', 'No, they are kept as unsellable.'), ('Is money from claims guaranteed?', 'No. The marketplace decides each claim.')]),
]
NAV = [('', 'Home'), ('products.html', 'Products'), ('how-it-works.html', 'How it works'),
       ('updates.html', "What's new"), ('about.html', 'About'), ('contact.html', 'Enquiry')]

ICONS = {
    'box': '<path d="M12 3l9 4.5v9L12 21l-9-4.5v-9z"/><path d="M3 7.500l9 4.500 9-4.500M12 12v9"/>',
    'scan': '<path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><path d="M7 9v6M10 9v6M14 9v6M17 9v6"/>',
    'label': '<path d="M5 3h14v18H5z"/><path d="M8 8h8M8 12h8M8 16h4"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l4 2"/>',
    'back': '<path d="M9 7H4V2"/><path d="M4 7a9 9 0 1 1-1 7"/>',
    'chart': '<path d="M4 20V4M4 20h16"/><path d="M8 16v-4M12 16V8M16 16v-6"/>',
    'team': '<circle cx="9" cy="8" r="3.500"/><path d="M3 20c0-4 3-6 6-6s6 2 6 6"/><path d="M16 5a3.500 3.500 0 0 1 0 6M18 14c2 1 3 3 3 6"/>',
}


def stamp(name):
    # changes when the file changes, so browsers never show a page with an old stylesheet
    return hashlib.md5(open(os.path.join(ROOT, name), 'rb').read()).hexdigest()[:8]


def card(icon, title, text, cls=''):
    return (f'<article class="card {cls} rv"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[icon]}</svg>'
            f'<h3>{title}</h3><p>{text}</p></article>')


def head(title, text):
    return f'<div class="head rv"><h2>{title}</h2><p>{text}</p></div>'


def banner(title, text):
    return (f'<div class="pagehead"><div class="bars code" aria-hidden="true"></div><div class="wrap">'
            f'<h1>{title}</h1><p>{text}</p></div></div>')


BAND = ('<section><div class="wrap"><div class="band rv"><div><h2>Want this for your company?</h2>'
        '<p>Tell us your channels and daily orders. We set it up and give you the login.</p></div>'
        '<a class="btn btn-pine" href="contact.html">Book a free demo</a></div></div></section>')


def page(file, title, desc, body, extra_ld=None, band=True):
    url = SITE + file
    ld = [{'@context': 'https://schema.org', '@type': 'Organization', 'name': 'SellOrganise',
           'url': SITE, 'logo': SITE + 'logo.png', 'email': 'support@sellorganise.online'}]
    if extra_ld:
        ld.append(extra_ld)
    links = ''
    for h, t in NAV:
        current = ' aria-current=page' if h == file or (h == 'products.html' and file in [p[0] for p in PRODUCTS]) else ''
        links += f'<a href="{h or "./"}"{current}>{t}</a>'
        if h == 'products.html':
            sub_links = ''.join(f'<a href="{p[0]}">{p[1]}</a>' for p in PRODUCTS)
            links = links[:links.rindex('<a ')] + f'<div class="drop"><a href="{h}"{current}>{t}</a><div>{sub_links}<a href="features.html">All features</a></div></div>'
    doc = f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SellOrganise">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121229">
<link rel="icon" href="logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Instrument+Sans:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={stamp("style.css")}">
<script>document.documentElement.className='js'</script>
<script type="application/ld+json">{json.dumps(ld)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header><div class="wrap">
<a class="logo" href="./"><img src="logo.png" alt="" width="34" height="34">SellOrganise</a>
<nav aria-label="Main">{links}</nav>
<a class="btn btn-mari" href="{APP}">Open app</a>
<button class="menu" aria-expanded="false">Menu</button>
</div></header>
<main id="main">
{body}
{BAND if band else ''}
</main>
<footer><div class="wrap">
<div>&copy; 2026 SellOrganise. Order and stock software for online sellers in India.</div>
<div><a href="features.html">Features</a><a href="{APP}">Web app</a><a href="./#download">Download</a><a href="privacy.html">Privacy</a><a href="mailto:support@sellorganise.online">support@sellorganise.online</a></div>
</div></footer>
<script src="app.js?v={stamp("app.js")}" defer></script>
</body>
</html>
'''
    open(os.path.join(ROOT, file or 'index.html'), 'w').write(doc)


ROT = ''.join(f'<span>{t}</span>' for t in ['one stock count', 'one label file', 'one order list', 'one scan table', 'one daily view', 'one stock count'])
TAPE = ''.join(f'<span>{t}</span>' for t in ['Flipkart', 'Amazon', 'Meesho', 'Etsy', 'Shopify', 'Orders', 'Labels', 'Stock', 'Returns']) * 2
STAGES = [('Order arrives', 'Flipkart and Amazon orders come in by themselves. Others come from their report files.'),
          ('Stock is blocked', 'The piece is held at once, so you do not promise it twice.'),
          ('Label is sorted', 'Labels are grouped by your SKU and courier, ready to print.'),
          ('Packed and checked', 'Scan the parcel and the item. A wrong item is caught.'),
          ('Sent or returned', 'Dispatch and returns are tracked against the same order.')]

page('', 'SellOrganise | Order and inventory management software for Flipkart, Amazon and Meesho sellers',
     'SellOrganise keeps orders, stock, shipping labels and returns of all your marketplace seller accounts in one app, on web, Windows and Android.',
     f'''<div class="hero"><div class="wrap">
<div><h1>All your seller panels,<span class="rot" aria-label="one place">{ROT}</span></h1>
<p>Order and inventory software for companies that sell on Flipkart, Amazon, Meesho and more. Pack faster, keep stock right and stop jumping between tabs.</p>
<div class="cta"><a class="btn btn-mari" href="contact.html">Book a free demo</a><a class="btn btn-line" href="how-it-works.html">See how it works</a></div></div>
<div class="sorter" aria-hidden="true"><div class="belt"></div><div class="scan"></div>
<div class="bins"><div class="bin"><b>12</b><small>Cycle light</small></div><div class="bin"><b>8</b><small>Cycle lock</small></div><div class="bin"><b>5</b><small>Induction grill</small></div></div></div>
</div><div class="tape" aria-hidden="true"><div>{TAPE}</div></div></div>
<section><div class="wrap">{head("One order, from start to finish", "Scroll and follow the parcel.")}
<div class="journey"><div class="track"><i></i></div><div class="parcel" aria-hidden="true"></div>
{''.join(f'<div class="stop"><h3>{t}</h3><p>{d}</p></div>' for t, d in STAGES)}</div></div></section>
<section class="white"><div class="wrap">{head("What it does for your team", "Every job between a new order and a closed return.")}<div class="cards">
{card('clock', 'Orders processed on a schedule', 'Set times and Flipkart orders are packed with labels made, even when your PC is off.', 'wide')}
{card('label', 'Label sorter', 'Drop label PDFs and get files sorted by SKU and courier.')}
{card('scan', 'Scan and pack', 'Verify each item before the parcel is closed.')}
{card('box', 'Inventory', 'One master SKU linked to every channel, with shelves and kits.', 'sun')}
{card('back', 'Returns and RTO', 'Receive by scanning, mark damage and track claims.')}
{card('chart', 'Reports', 'Sales, dispatch, returns and stock, in Excel.')}
{card('team', 'Your team', 'Company admin adds users and chooses what each one sees.', 'wide')}
</div></div></section>
<section class="dark"><div class="wrap split"><div class="rv">{head("Stock that stays honest", "Press the buttons and watch the count. This is the same rule the app follows.")}<a class="btn btn-mari" href="features.html">All features</a></div>
<div class="stockbox rv"><div>Pieces free to sell (sample)</div><div class="num">25</div>
<div class="row"><button type="button" data-a="order">New order</button><button type="button" data-a="cancel">Cancel, no label yet</button><button type="button" data-a="late">Cancel after label</button></div>
<ul class="log" aria-live="polite"></ul></div></div></section>
<section id="download"><div class="wrap">{head("Use it on every screen", "One login for web, Windows and Android.")}<div class="cards">
<a class="card rv" href="{APP}" style="text-decoration:none"><h3>Web app</h3><p>Opens in any browser. Nothing to install.</p></a>
<a class="card rv" href="{DL}SellOrganise-Setup.exe" style="text-decoration:none"><h3>Windows PC</h3><p>Download SellOrganise-Setup.exe.</p></a>
<a class="card rv" href="{DL}SellOrganise.apk" style="text-decoration:none"><h3>Android phone</h3><p>Download the APK and allow the install.</p></a>
</div></div></section>''',
     {'@context': 'https://schema.org', '@type': 'SoftwareApplication', 'name': 'SellOrganise', 'applicationCategory': 'BusinessApplication',
      'operatingSystem': 'Web, Windows, Android', 'url': SITE})


def block(title, text, points, visual, cls='', flip=False):
    words = f'<div class="rv"><h2>{title}</h2><p style="margin-top:16px">{text}</p><ul class="list">{"".join(f"<li>{p}</li>" for p in points)}</ul></div>'
    parts = [words, f'<div class="rv">{visual}</div>']
    return f'<section class="{cls}"><div class="wrap split">{"".join(reversed(parts) if flip else parts)}</div></section>'


def rows(data):
    return '<div class="mock">' + ''.join(
        f'<div class="r"><span>{a}</span><span class="meter"><i style="--w:{w}%"></i></span><span class="pill {c}">{b}</span></div>'
        for a, w, b, c in data) + '<small>Sample data</small></div>'


SORT = '<div class="sortdemo" aria-hidden="true">' + ''.join(
    f'<div data-k="{k}" style="--c:{c}"><span>{k}</span><span class="code"></span></div>'
    for k, c in [('Cycle lock, courier 2', '#FF6B4A'), ('Cycle light, courier 1', '#1A1B3A'), ('Induction grill, courier 1', '#A5A0FF'), ('Cycle light, courier 2', '#1A1B3A'), ('Cycle lock, courier 1', '#FF6B4A')]) + '</div>'

page('features.html', 'Features | SellOrganise multi-channel order, label and inventory software',
     'Shipments, picklists, manifests, scan and pack, label sorting, inventory with kits, returns and reports for marketplace sellers.',
     banner('Everything between order and return', 'Built around the daily work of a packing team.') +
     block('Orders and shipments', 'Move orders from new to dispatched without opening each seller panel.',
           ['Flipkart and Amazon orders by API', 'Picklists and courier manifest sheets', 'Filters by channel, SKU, courier and time left', 'Scheduled processing for Flipkart'],
           rows([('New', 80, '12', 'y'), ('Picked', 55, '8', ''), ('Ready to ship', 40, '6', ''), ('Dispatched', 92, '31', '')])) +
     block('Label sorter', 'Drop Flipkart, Amazon or Meesho label PDFs. The platform is detected for you.',
           ['Sorted by SKU, then courier', 'Cropped to 3x5 or 4x6', 'Your SKU printed on each label', 'Search a saved label by order or tracking ID'], SORT, 'white', True) +
     block('Inventory', 'One count for every product, however many channels sell it.',
           ['Master SKU linked to each channel SKU', 'Stock by shelf, kits and bundles', 'Every change logged', 'Stock update to Amazon and Flipkart listings'],
           rows([('SKU-001, shelf A1', 82, 'In stock', ''), ('SKU-002, shelf A2', 18, 'Low', 'y'), ('KIT-003, shelf B1', 61, 'In stock', '')])) +
     block('Returns, reports and team', 'Close the loop and see what happened each day.',
           ['Scan to receive returns and RTO', 'Putaway lists for cancelled parcels', 'Excel reports and daily summaries', 'Admin and staff logins'],
           rows([('Returns received', 70, '7', ''), ('Claims to raise', 22, '2', 'y'), ('Reports ready', 100, 'Today', '')]), 'white', True))

for file, name, title, line, desc, points, steps, faq in PRODUCTS:
    page(file, f'{name} | SellOrganise', desc,
         banner(title, line) +
         '<section><div class="wrap split" style="align-items:start"><div class="rv"><h2>What you get</h2><ul class="list">' +
         ''.join(f'<li>{p}</li>' for p in points) + '</ul></div><div class="faq rv"><h2 style="margin-bottom:22px">Questions</h2>' +
         ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</div></div></section>' +
         '<section class="white"><div class="wrap">' + head('How it works', 'Three steps.') + '<div class="cards">' +
         ''.join(f'<article class="card rv"><h3>{i}. {t}</h3><p>{d}</p></article>' for i, (t, d) in enumerate(steps, 1)) + '</div></div></section>',
         {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
             {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})

page('products.html', 'Products | SellOrganise for marketplace sellers', 'Order management, inventory, label sorting and returns for Flipkart, Amazon and Meesho sellers.',
     banner('Four tools, one login', 'Use them together: the same order moves through each one.') +
     '<section><div class="wrap"><div class="cards">' +
     ''.join(f'<a class="card wide rv" style="grid-column:span 3;text-decoration:none" href="{p[0]}"><h3>{p[1]}</h3><p>{p[3]}</p></a>' for p in PRODUCTS) +
     '</div></div></section>')

STEPS = [('Send an enquiry', 'Tell us which channels you sell on and about how many orders you ship each day.'),
         ('We set you up', 'We create your company account and help connect your channels.'),
         ('Get your login', 'Your company admin receives an email with the sign-in details.'),
         ('Add your team', 'The admin creates users and decides what each one can see.'),
         ('Run your day', 'Process orders, print sorted labels, scan and pack, and check stock.')]
page('how-it-works.html', 'How it works | Get SellOrganise for your company',
     'Enquire, get your company account set up, add your team and run orders, labels and stock from one app.',
     banner('From enquiry to first parcel', 'There is no public sign-up. We set up each company ourselves.') +
     '<section><div class="wrap"><div class="line">' + ''.join(f'<article><h3>{t}</h3><p>{d}</p></article>' for t, d in STEPS) + '</div></div></section>')

page('updates.html', "What's new in SellOrganise", 'Latest features and fixes in the SellOrganise web, Windows and Android apps.',
     banner("What's new", 'Newest first. Apps show an update popup by themselves.') +
     '<section><div class="wrap news">' + ''.join(f'<article><h2>{t}</h2><p>{d}</p></article>' for t, d in NEWS) + '</div></section>', band=False)

# Our team: _build/team.json is a list of {"name", "role", "photo"}; photos go in team/.
# The section is shown only once real people are listed.
TEAM = json.load(open(os.path.join(ROOT, '_build/team.json')))


def person(m):
    name = html.escape(m['name'])
    face = (f'<img src="{html.escape(m["photo"])}?v={stamp(m["photo"])}" alt="{name}" loading="lazy">' if m.get('photo')
            else f'<span>{"".join(w[0] for w in name.split()[:2])}</span>')
    return f'<figure class="person rv"><div>{face}</div><figcaption><b>{name}</b>{html.escape(m["role"])}</figcaption></figure>'


TEAM_HTML = ('<section class="white"><div class="wrap">' + head('The people behind SellOrganise', '“We sell online ourselves, so we build every screen for the person packing the next order.”') +
             '<div class="team">' + ''.join(person(m) for m in TEAM) + '</div></div></section>') if TEAM else ''

page('about.html', 'About SellOrganise | Built by online sellers in India', 'SellOrganise is made by a team that sells online and needed one place for orders, stock and labels.',
     banner('Made by people who pack parcels', 'We sell online ourselves. We built SellOrganise to run our own seller accounts, and use it every day.') +
     '<section><div class="wrap"><div class="cards">' +
     card('box', 'From our own shelf', 'Features start from a real problem in daily dispatch.') +
     card('team', 'Set up with you', 'Each company is set up by us, with a person to talk to.') +
     card('scan', 'Careful with data', 'Login codes by email, access by role, and labels deleted after a set time. <a href="privacy.html">Privacy and data handling</a>.') +
     '</div></div></section>' + TEAM_HTML)

FAQ = [('Can I sign up on my own?', 'No. Send an enquiry and we set up your company account.'),
       ('Which channels work?', 'Flipkart and Amazon connect by API for orders. Meesho, Etsy and Shopify work through their files.'),
       ('Does it work on a phone?', 'Yes. There is an Android app, and the web app opens in any phone browser.'),
       ('How much does it cost?', 'It depends on your order volume. Send an enquiry and we will tell you.')]
page('contact.html', 'Enquiry | Contact SellOrganise', 'Send an enquiry for SellOrganise order and inventory software for your company.',
     banner('Book a free demo', 'Send your details and we reply by phone or email.') + f'''<section><div class="wrap split" style="align-items:start">
<form id="enquiry" action="{ENQUIRY}" method="post">
<label>Your name<input name="name" required maxlength="80" autocomplete="name"></label>
<label>Company<input name="company" maxlength="100" autocomplete="organization"></label>
<label>City<input name="city" maxlength="60" autocomplete="address-level2"></label>
<label>Interested in<select name="product"><option>Everything</option>{"".join(f"<option>{p[1]}</option>" for p in PRODUCTS)}</select></label>
<label>Mobile number<input name="phone" required type="tel" inputmode="tel" pattern="[0-9+ \\-]{{10,15}}" maxlength="15" autocomplete="tel"></label>
<label>Email<input name="email" required type="email" maxlength="120" autocomplete="email"></label>
<label>Orders per day<select name="orders"><option>Under 20</option><option>20 to 100</option><option>100 to 500</option><option>Over 500</option></select></label>
<label>Main channel<select name="channel"><option>Flipkart</option><option>Amazon</option><option>Meesho</option><option>More than one</option><option>All channels</option><option>Other</option></select></label>
<label class="full">What do you need?<textarea name="message" rows="4" maxlength="1000"></textarea></label>
<input class="hp" name="so_trap" tabindex="-1" autocomplete="new-password" data-lpignore="true" data-1p-ignore aria-hidden="true">
<p class="full" style="font-size:14px">We use these details only to answer you. See <a href="privacy.html">privacy</a>.</p>
<button class="btn btn-pine full" type="submit">Send enquiry</button>
<div class="msg" role="status"></div></form>
<div class="faq"><h2 style="margin-bottom:22px">Questions</h2>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}
<p style="margin-top:24px">Email: <a href="mailto:support@sellorganise.online">support@sellorganise.online</a></p></div></div></section>''',
     {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
         {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}, band=False)

old = open(os.path.join(ROOT, '_build/privacy_body.html')).read()
page('privacy.html', 'Privacy and data handling | SellOrganise', 'What SellOrganise stores, why, who can see it and how long it is kept.',
     banner('Privacy and data handling', 'Last updated 28 December 2026.') + f'<section><div class="wrap prose">{old}</div></section>', band=False)

pages = [''] + [p for p, _ in NAV if p] + [p[0] for p in PRODUCTS] + ['features.html', 'privacy.html']
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
     ''.join(f'<url><loc>{SITE}{p}</loc><lastmod>2026-12-28</lastmod></url>\n' for p in pages) + '</urlset>\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n')
print('built', len(pages))
