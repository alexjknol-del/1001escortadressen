#!/usr/bin/env python3
"""Generator voor 1001escortadressen.nl. Alleen standaardbibliotheek."""

import os
import shutil
import html as htmlmod
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
DOMAIN = "https://1001escortadressen.nl"
MAIL = "info@1001escortadressen.nl"
TODAY = date.today().isoformat()

TMC = "https://www.gigolo-services.com/"
TMC_MANNEN = "https://www.gigolo-services.com/escorts/mannen/"
TMC_VROUWEN = "https://www.gigolo-services.com/escorts/vrouwen/"
TMC_BOEKEN = "https://www.gigolo-services.com/gigolo-boeken/"
TMC_TARIEVEN = "https://www.gigolo-services.com/gigolo-tarieven/"
TMC_WERKWIJZE = "https://www.gigolo-services.com/werkwijze/"
TMC_GARANTIE = "https://www.gigolo-services.com/gigolo-escort-garantie/"
TMC_CONTACT = "https://www.gigolo-services.com/gigolo-contact/"
TMC_FAQ = "https://www.gigolo-services.com/faq-categorieen/"
TMC_BETALEN = "https://www.gigolo-services.com/gigolo-boeken/betalen/"
TMC_MOGELIJK = "https://www.gigolo-services.com/escort-mogelijkheden/"
TMC_AMS = "https://www.gigolo-services.com/gigolo-amsterdam/"
TMC_EN = "https://www.gigolo-escort.co.uk/"

PAGES = []


def ext(url, text):
    return ('<a class="ext" href="%s" rel="nofollow noopener" target="_blank">%s</a>' % (url, text))


CSS = """
:root{
  --paper:#faf6f0; --card:#fffdfa; --ink:#241f1c; --muted:#6d635b;
  --line:#e5dbcf; --line2:#d5c8b8; --wine:#8a2b3a; --wine2:#6d1f2c; --sand:#f0e7db;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);
  font:16.5px/1.68 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
img{max-width:100%;height:auto}
a{color:var(--wine);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
a:hover{color:var(--wine2)}
.wrap{max-width:1140px;margin:0 auto;padding:0 22px}
.skip{position:absolute;left:-9999px}
.skip:focus{left:10px;top:10px;background:var(--wine);color:#fff;padding:8px 14px;z-index:99}

header.top{background:var(--card);border-bottom:2px solid var(--wine)}
.bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px;padding:16px 22px}
.logo{display:flex;align-items:baseline;gap:9px;text-decoration:none;color:var(--ink)}
.logo b{font-size:25px;font-weight:800;letter-spacing:-.02em;color:var(--wine)}
.logo span{font-size:14px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:var(--muted)}
.lang{font-size:12px;font-weight:700;letter-spacing:.1em}
.lang a{text-decoration:none;color:var(--muted)}
.lang a:hover{color:var(--wine)}
.lang b{color:var(--wine)}
nav.main{background:var(--sand);border-bottom:1px solid var(--line2)}
nav.main ul{list-style:none;display:flex;flex-wrap:wrap;gap:0;margin:0;padding:0}
nav.main li{border-right:1px solid var(--line2)}
nav.main li:first-child{border-left:1px solid var(--line2)}
nav.main a{display:block;padding:11px 15px;font-size:14px;font-weight:600;color:#4a423b;text-decoration:none}
nav.main a:hover{background:var(--wine);color:#fff}
nav.main a[aria-current="page"]{background:var(--card);color:var(--wine)}

.head{background:var(--card);border-bottom:1px solid var(--line);padding:46px 0 40px}
.eyebrow{display:inline-block;font-size:11.5px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;
  color:#fff;background:var(--wine);padding:4px 10px;border-radius:2px;margin:0 0 16px}
h1{font-size:clamp(27px,4vw,42px);line-height:1.15;margin:0 0 14px;font-weight:800;letter-spacing:-.02em}
.lead{font-size:19px;color:#4c443d;max-width:66ch;margin:0}
h2{font-size:clamp(21px,2.4vw,27px);line-height:1.25;margin:46px 0 12px;font-weight:800;letter-spacing:-.01em}
h2::after{content:"";display:block;width:44px;height:3px;background:var(--wine);margin-top:9px}
h3{font-size:18.5px;margin:28px 0 8px;font-weight:700}
p{margin:0 0 16px;max-width:76ch}
ul.body,ol.body{max-width:76ch;padding-left:20px}
ul.body li,ol.body li{margin:0 0 8px}
main{padding:34px 0 10px}
.section{padding:6px 0 26px}
.cols{display:grid;gap:38px;grid-template-columns:minmax(0,1fr) 300px;align-items:start}
aside .box{background:var(--card);border:1px solid var(--line);border-top:3px solid var(--wine);
  padding:18px 20px;border-radius:3px;margin:0 0 18px}
aside h4{margin:0 0 10px;font-size:15px;font-weight:800}
aside p,aside li{font-size:14.5px;color:#544c45}
aside ul{margin:0;padding-left:18px}
aside li{margin:0 0 6px}

.btn{display:inline-block;background:var(--wine);color:#fff;text-decoration:none;font-weight:700;
  font-size:14.5px;padding:12px 22px;border-radius:3px}
.btn:hover{background:var(--wine2);color:#fff}
.btn.line{background:transparent;color:var(--wine);border:1.5px solid var(--wine)}
.btn.line:hover{background:var(--wine);color:#fff}
.cta{margin:20px 0 6px;display:flex;flex-wrap:wrap;gap:10px}

ol.steps{list-style:none;counter-reset:s;padding:0;margin:24px 0;max-width:76ch}
ol.steps li{counter-increment:s;position:relative;padding:0 0 20px 52px;margin:0}
ol.steps li::before{content:counter(s);position:absolute;left:0;top:0;width:34px;height:34px;
  background:var(--wine);color:#fff;border-radius:50%;display:flex;align-items:center;
  justify-content:center;font-weight:800;font-size:15px}
ol.steps strong{display:block;margin:5px 0 3px;font-size:17px}

.tiles{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(228px,1fr));margin:22px 0}
.tile{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--wine);
  padding:16px 18px;border-radius:0 3px 3px 0}
.tile h3{margin:0 0 6px;font-size:17px}
.tile p{font-size:14.5px;color:#5b524a;margin:0 0 10px}
.tile a{font-size:14.5px;font-weight:700}

.plist{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(258px,1fr));margin:22px 0}
.pitem{background:var(--card);border:1px solid var(--line);border-radius:3px;padding:18px}
.pitem .flag{display:inline-block;font-size:10.5px;font-weight:800;letter-spacing:.13em;
  text-transform:uppercase;color:var(--wine);background:#f6e7e9;border:1px solid #e6c9cd;
  padding:3px 7px;border-radius:2px;margin:0 0 10px}
.pitem h3{margin:0 0 3px;font-size:17.5px}
.pitem .m{font-size:14px;color:var(--muted);margin:0 0 9px}
.pitem p{font-size:14.5px;color:#574f47;margin:0 0 11px}

.warn{background:#fdf4ef;border:1px solid #ecd9c9;border-left:4px solid var(--wine);
  padding:16px 18px;margin:22px 0;border-radius:0 3px 3px 0}
.warn p{margin:0 0 9px;font-size:15.5px}
.warn p:last-child{margin:0}

table.t{width:100%;border-collapse:collapse;margin:20px 0;font-size:15.5px;background:var(--card)}
table.t th,table.t td{text-align:left;padding:10px 12px;border:1px solid var(--line);vertical-align:top}
table.t th{background:var(--sand);font-weight:700}

dl.q{margin:20px 0;max-width:76ch}
dl.q dt{font-weight:700;margin:20px 0 5px;font-size:17px;color:var(--wine2)}
dl.q dd{margin:0;color:#4f4740}

.crumbs{font-size:13.5px;color:var(--muted);margin:0 0 14px}
.crumbs a{color:var(--muted)}

footer.bot{background:#2a2320;color:#cfc5bb;margin-top:52px;padding:40px 0 46px;font-size:14.5px}
footer.bot a{color:#f0e3d6}
footer.bot a:hover{color:#fff}
.fc{display:grid;gap:26px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.fc h4{margin:0 0 10px;font-size:12px;letter-spacing:.15em;text-transform:uppercase;color:#e0a9b1;font-weight:800}
.fc ul{list-style:none;margin:0;padding:0}
.fc li{margin:0 0 7px}
.fine{border-top:1px solid #453b36;margin-top:30px;padding-top:18px;display:flex;flex-wrap:wrap;
  gap:8px 20px;justify-content:space-between;font-size:13.5px;color:#a99e94}
.age{border:1px solid #5c4f48;border-radius:2px;padding:2px 7px;font-size:12px;font-weight:700}

@media (max-width:900px){.cols{grid-template-columns:1fr}}
@media (max-width:620px){
  nav.main ul{flex-direction:column}
  nav.main li{border-left:0 !important;border-right:0;border-bottom:1px solid var(--line2)}
  .head{padding:32px 0 28px}
}
"""

NAV_NL = [("/", "Home"), ("/bureau-kiezen/", "Bureau kiezen"),
          ("/voorbeeldprofielen/", "Voorbeeldprofielen"), ("/kosten/", "Kosten"),
          ("/boeken/", "Boeken"), ("/regio/", "Regio's"), ("/over/", "Over"), ("/contact/", "Contact")]
NAV_EN = [("/en/", "Home"), ("/en/choosing-an-agency/", "Choosing"),
          ("/en/example-profiles/", "Example profiles"), ("/en/costs/", "Costs"),
          ("/en/booking/", "Booking"), ("/en/regions/", "Regions"), ("/en/about/", "About"),
          ("/en/contact/", "Contact")]

FOOT_NL = [
    ("Kiezen", [("/bureau-kiezen/", "Waar op letten"),
                ("/bureau-of-advertentiesite/", "Bureau of advertentiesite"),
                ("/voorbeeldprofielen/", "Voorbeeldprofielen"),
                ("/kosten/", "Kosten en tarieven")]),
    ("Boeken", [("/boeken/", "Stap voor stap"), ("/discretie/", "Discretie en privacy"),
                ("/voor-vrouwen/", "Voor vrouwen"), ("/voor-stellen/", "Voor stellen M-V")]),
    ("Regio's", [("/regio/amsterdam/", "Amsterdam"), ("/regio/rotterdam/", "Rotterdam"),
                 ("/regio/den-haag/", "Den Haag"), ("/regio/", "Alle regio's")]),
]
FOOT_EN = [
    ("Choosing", [("/en/choosing-an-agency/", "What to look for"),
                  ("/en/example-profiles/", "Example profiles"),
                  ("/en/costs/", "Costs and rates")]),
    ("Booking", [("/en/booking/", "Step by step"), ("/en/privacy-and-discretion/", "Discretion"),
                 ("/en/for-women/", "For women"), ("/en/for-couples/", "For couples")]),
    ("Regions", [("/en/regions/", "All regions")]),
]

TAG_NL = ("1001 Escortadressen zet op een rij hoe gigolo bureaus en escort bureaus in Nederland en "
          "België werken, wat een boeking kost en waaraan een serieuze aanbieder te herkennen is. "
          "De site bemiddelt niet en heeft geen eigen aanbod.")
TAG_EN = ("1001 Escortadressen sets out how gigolo agencies and escort agencies in the Netherlands and "
          "Belgium work, what a booking costs and how to recognise a serious provider. The site is not "
          "an agency and has no roster of its own.")


def layout(path, title, desc, body, lang="nl", alt=None):
    nav = NAV_NL if lang == "nl" else NAV_EN
    foot = FOOT_NL if lang == "nl" else FOOT_EN
    tag = TAG_NL if lang == "nl" else TAG_EN
    skip = "Ga naar inhoud" if lang == "nl" else "Skip to content"
    canon = DOMAIN + path

    items = "".join('<li><a href="%s"%s>%s</a></li>'
                    % (h, ' aria-current="page"' if h == path else "", htmlmod.escape(t))
                    for h, t in nav)
    navlabel = "Hoofdmenu" if lang == "nl" else "Main menu"
    navhtml = '<nav class="main" aria-label="%s"><div class="wrap"><ul>%s</ul></div></nav>' % (navlabel, items)

    if lang == "nl":
        langhtml = '<div class="lang"><b>NL</b> / <a href="%s" hreflang="en">EN</a></div>' % (alt or "/en/")
    else:
        langhtml = '<div class="lang"><a href="%s" hreflang="nl">NL</a> / <b>EN</b></div>' % (alt or "/")

    fc = []
    for head, links in foot:
        lis = "".join('<li><a href="%s">%s</a></li>' % (h, htmlmod.escape(t)) for h, t in links)
        fc.append("<div><h4>%s</h4><ul>%s</ul></div>" % (htmlmod.escape(head), lis))
    if lang == "nl":
        fc.append('<div><h4>Contact</h4><ul><li><a href="mailto:%s">%s</a></li>'
                  '<li>Antwoord doorgaans binnen een werkdag</li></ul></div>' % (MAIL, MAIL))
        fine = ('<div>&copy; %s 1001 Escortadressen</div><div>'
                '<a href="/privacyverklaring/">Privacyverklaring</a> &middot; '
                '<a href="/cookiebeleid/">Cookiebeleid</a> &middot; '
                '<span class="age">18+</span></div>') % date.today().year
    else:
        fc.append('<div><h4>Contact</h4><ul><li><a href="mailto:%s">%s</a></li>'
                  '<li>Replies usually within one working day</li></ul></div>' % (MAIL, MAIL))
        fine = ('<div>&copy; %s 1001 Escortadressen</div><div>'
                '<a href="/en/privacy-policy/">Privacy statement</a> &middot; '
                '<a href="/en/cookies/">Cookie policy</a> &middot; '
                '<span class="age">18+</span></div>') % date.today().year

    altlink = ""
    if alt:
        other = "en" if lang == "nl" else "nl"
        altlink = '<link rel="alternate" hreflang="%s" href="%s%s">' % (other, DOMAIN, alt)
    home = "/" if lang == "nl" else "/en/"
    sub = "Gigolo en escort bureaus" if lang == "nl" else "Gigolo and escort agencies"

    return """<!doctype html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<link rel="alternate" hreflang="%s" href="%s">
%s
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:type" content="website">
<meta property="og:url" content="%s">
<meta name="rating" content="adult">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body>
<a class="skip" href="#inhoud">%s</a>
<header class="top"><div class="wrap bar">
  <a class="logo" href="%s"><b>1001</b><span>%s</span></a>
  %s
</div></header>
%s
%s
<footer class="bot"><div class="wrap">
  <div class="fc">%s</div>
  <p style="max-width:82ch;margin:26px 0 0;font-size:14px;color:#b8ada3">%s</p>
  <div class="fine">%s</div>
</div></footer>
</body>
</html>
""" % (lang, htmlmod.escape(title), htmlmod.escape(desc), canon, lang, canon, altlink,
       htmlmod.escape(title), htmlmod.escape(desc), canon, skip, home, sub, langhtml,
       navhtml, body, "".join(fc), htmlmod.escape(tag), fine)


def page(path, title, desc, body, lang="nl", alt=None):
    PAGES.append((path, title, desc, body, lang, alt))


def head(eyebrow, h1, lead):
    return ('<section class="head"><div class="wrap"><p class="eyebrow">%s</p><h1>%s</h1>'
            '<p class="lead">%s</p></div></section>' % (eyebrow, h1, lead))


def crumbs(items, lang="nl"):
    hb = "/" if lang == "nl" else "/en/"
    parts = ['<a href="%s">Home</a>' % hb]
    for label, href in items[:-1]:
        parts.append('<a href="%s">%s</a>' % (href, label))
    parts.append(items[-1][0])
    return '<p class="crumbs">%s</p>' % " / ".join(parts)


def artikel(path, eyebrow, h1, lead, body, aside, title, desc, lang="nl", alt=None, crumb=None):
    b = head(eyebrow, h1, lead)
    inner = crumbs(crumb, lang) if crumb else ""
    b += ('<main id="inhoud"><div class="wrap"><div class="cols"><div class="section">%s%s</div>'
          '<aside>%s</aside></div></div></main>' % (inner, body, aside))
    page(path, title, desc, b, lang, alt)

ASIDE_KORT = ("""
<div class="box"><h4>In het kort</h4><ul>
<li>Minimale boeking: twee uur</li>
<li>Eerste twee uur: ongeveer 500 tot 650 euro</li>
<li>Reiskosten komen er apart bij</li>
<li>Bij The Men's Company geen toeslag voor stellen M-V</li>
<li>Deel vooruit, restant contant</li>
</ul></div>
<div class="box"><h4>Waar wel geboekt wordt</h4>
<p>1001 Escortadressen bemiddelt niet. Voor een werkelijke aanvraag: %s, bestaand sinds 2009.</p>
<p><a class="btn line" href="%s" rel="nofollow noopener" target="_blank">Naar The Men's Company</a></p>
</div>""")

ASIDE_LINKS = ("""
<div class="box"><h4>Verder lezen</h4><ul>
<li><a href="/bureau-kiezen/">Waar op letten bij een bureau</a></li>
<li><a href="/bureau-of-advertentiesite/">Bureau of advertentiesite</a></li>
<li><a href="/kosten/">Kosten en tarieven</a></li>
<li><a href="/boeken/">Boeken stap voor stap</a></li>
<li><a href="/discretie/">Discretie en privacy</a></li>
<li><a href="/vragen/">Veelgestelde vragen</a></li>
</ul></div>""")


def aside_nl(extra=""):
    return (ASIDE_KORT % (ext(TMC, "The Men's Company"), TMC)) + ASIDE_LINKS + extra


ASIDE_EN = """
<div class="box"><h4>In short</h4><ul>
<li>Minimum booking: two hours</li>
<li>First two hours: roughly 500 to 650 euro</li>
<li>Travel costs are charged separately</li>
<li>No M-F couples surcharge at The Men's Company</li>
<li>Advance to the agency, remainder in cash</li>
</ul></div>
<div class="box"><h4>Where bookings are made</h4>
<p>1001 Escortadressen is not an agency. For an actual request: %s, operating since 2009.</p>
<p><a class="btn line" href="%s" rel="nofollow noopener" target="_blank">Go to The Men's Company</a></p>
</div>
<div class="box"><h4>Read on</h4><ul>
<li><a href="/en/choosing-an-agency/">What to look for</a></li>
<li><a href="/en/costs/">Costs and rates</a></li>
<li><a href="/en/booking/">Booking step by step</a></li>
<li><a href="/en/privacy-and-discretion/">Discretion and privacy</a></li>
<li><a href="/en/faq/">Frequently asked questions</a></li>
</ul></div>""" % (ext(TMC_EN, "The Men's Company"), TMC_EN)

PROF = [
    dict(slug="bram", naam="Bram", soort="gigolo", leeftijd=32, plaats="Groningen",
         gebied="Noord-Nederland en Overijssel", tag="Rustige eerste kennismaking",
         wat=("Buiten de Randstad is het aanbod dunner. Een profiel met een noordelijke standplaats "
              "wordt daarom vaak geboekt door mensen die anders twee uur reiskosten zouden betalen "
              "voor iemand uit Amsterdam."),
         betekent=("De vermelding 'rustige eerste kennismaking' komt bij bureaus voor bij mannen die "
                   "vaak worden gevraagd door vrouwen die dit voor het eerst doen. In de praktijk "
                   "betekent het dat er tijd wordt genomen voor een gesprek voordat er iets anders "
                   "gebeurt."),
         opletten=("Een klein werkgebied is geen beperking maar een aanwijzing. Voor een boeking in "
                   "Zeeland is deze standplaats onlogisch en zullen de reiskosten dat laten zien.")),
    dict(slug="thomas", naam="Thomas", soort="gigolo", leeftijd=36, plaats="Breda",
         gebied="Brabant, Zeeland en Vlaanderen", tag="Veel geboekt door stellen",
         wat=("Brabantse standplaatsen bedienen zowel Zuid-Nederland als Vlaanderen. Voor Antwerpen "
              "of Gent scheelt dat aanzienlijk in reistijd vergeleken met iemand uit de Randstad."),
         betekent=("Bij profielen die op stellen zijn gericht, hoort in de beschrijving te staan hoe "
                   "de rolverdeling werkt. Een bureau dat dat niet opschrijft, laat het aan het "
                   "toeval over, en dat is precies waar het bij een trio misgaat."),
         opletten=("Ervaring met stellen is iets anders dan bereid zijn een stel te ontvangen. Bij "
                   "twijfel is dat een vraag om vooraf aan het bureau te stellen.")),
    dict(slug="olivier", naam="Olivier", soort="gigolo", leeftijd=44, plaats="Den Haag",
         gebied="Randstad, op aanvraag verder", tag="Gesprek en gezelschap voorop",
         wat=("Oudere profielen worden vaker geboekt voor afspraken die met een diner of een "
              "voorstelling beginnen. De beschrijving gaat dan meer over gezelschap dan over "
              "uiterlijk."),
         betekent=("Als een bureau de nadruk legt op gesprek, is dat meestal geen omweg. Voor een "
                   "deel van de klanten is dat precies de reden om te boeken en is het intieme deel "
                   "ondergeschikt."),
         opletten=("Bij afspraken die buitenshuis beginnen, loopt de duur snel op. Een diner plus de "
                   "rest van de avond is eerder vier uur dan twee, en dat verandert het bedrag.")),
    dict(slug="kevin", naam="Kevin", soort="gigolo", leeftijd=27, plaats="Arnhem",
         gebied="Gelderland, Overijssel en Duitse grensstreek", tag="Sportief, korte reisafstanden",
         wat=("Een jongere gezelschapsheer met een standplaats in het oosten wordt zowel in Nederland "
              "als net over de Duitse grens geboekt."),
         betekent=("Leeftijd zegt in dit werk minder dan het aantal jaren dat iemand bij een bureau "
                   "zit. Bureaus die persoonlijk selecteren, noemen dat desgevraagd."),
         opletten=("Bij aanbieders zonder bureau erachter zijn jonge profielen oververtegenwoordigd "
                   "en de foto's het minst betrouwbaar. Dat is een reden om de herkomst te "
                   "controleren.")),
    dict(slug="lieke", naam="Lieke", soort="escort", leeftijd=29, plaats="Utrecht",
         gebied="Midden-Nederland", tag="Doet dit naast een baan",
         wat=("Escort dames die via een bureau aan stellen worden voorgesteld, doen dit vrijwel altijd "
              "als nevenactiviteit. De beschrijving vermeldt dan een beperkt aantal afspraken per "
              "maand."),
         betekent=("Minder beschikbaarheid, meestal meer betrokkenheid tijdens de afspraak zelf. Voor "
                   "wie ruim vooruit plant, is dat geen bezwaar."),
         opletten=("Een agenda die maar een paar avonden per maand ruimte heeft, betekent dat een "
                   "aanvraag op korte termijn zelden lukt.")),
    dict(slug="fenna", naam="Fenna", soort="escort", leeftijd=34, plaats="Zwolle",
         gebied="Overijssel, Flevoland en Gelderland", tag="Ervaren met koppels",
         wat=("Buiten de grote steden is het aanbod escort dames beperkt. Bureaus lossen dat op door "
              "iemand uit een aangrenzende regio voor te stellen, met de reiskosten die daarbij "
              "horen."),
         betekent=("'Ervaren met koppels' hoort onderbouwd te zijn met beoordelingen van stellen. Bij "
                   "een bureau zijn die aan werkelijke boekingen gekoppeld."),
         opletten=("Bij een trio hoort een voorbespreking met beide partners. Een bureau dat alleen "
                   "met de aanvrager praat, slaat een stap over.")),
    dict(slug="mirjam", naam="Mirjam", soort="escort", leeftijd=41, plaats="Amsterdam",
         gebied="Randstad", tag="Rustige aanpak, vaste klantenkring",
         wat=("Profielen die vermelden dat iemand vaker met dezelfde mensen afspreekt, wijzen op een "
              "vollere agenda en een stabielere manier van werken."),
         betekent=("Een vaste klantenkring is voor een deel van de klanten juist de reden om te "
                   "boeken: bekend terrein, minder onzekerheid vooraf."),
         opletten=("Vollere agenda betekent verder vooruit aanvragen. Enkele weken is bij dit soort "
                   "profielen geen uitzondering.")),
    dict(slug="yasmin", naam="Yasmin", soort="escort", leeftijd=26, plaats="Rotterdam",
         gebied="Zuid-Holland en Brabant", tag="Spontaan, korte boekingen",
         wat=("Een profiel gericht op kortere boekingen in de eigen regio houdt de reiskosten laag en "
              "de drempel om te boeken lager."),
         betekent=("Korte boekingen betekent twee uur, de gangbare minimumduur. Voor een afspraak "
                   "verder weg zal het bureau een langere boeking voorstellen."),
         opletten=("Spontaan zegt iets over de sfeer, niet over beschikbaarheid vanavond. Dat is twee "
                   "keer verschillende informatie die vaak door elkaar wordt gehaald.")),
]

FLAG_NL = (
    '<div class="warn"><p><strong>Voorbeeldprofiel.</strong> De persoon op deze pagina bestaat niet en '
    'is niet te boeken. Het profiel is uitgewerkt om te laten zien welke gegevens een bureau vermeldt en '
    'wat die gegevens waard zijn. Werkelijke profielen, met foto\'s en beoordelingen, staan bij bestaande '
    'bureaus zoals %s.</p></div>' % ext(TMC, "The Men's Company"))

# ---------------------------------------------------------------- home

home = head("Overzicht van gigolo bureaus en escort bureaus",
            "Duizend adressen, en geen enkele manier om ze uit elkaar te houden",
            "Wie zoekt naar een gigolo of een escort vindt binnen een minuut honderden websites die "
            "allemaal hetzelfde beloven. 1001 Escortadressen legt uit welke verschillen er werkelijk "
            "toe doen: wie er achter een site zit, wat een boeking kost en wat er met gegevens "
            "gebeurt.")

home += """
<main id="inhoud"><div class="wrap"><div class="cols"><div class="section">

<h2>Het probleem met de zoekresultaten</h2>
<p>De naam van deze site is niet toevallig gekozen. Wie in een zoekmachine iets intikt over een gigolo
of een escort, krijgt eindeloos veel adressen te zien, en de eerste tien zien er precies hetzelfde uit
als de volgende honderd. Dezelfde foto's komen op meerdere sites voor. Dezelfde teksten ook. Wat
ontbreekt is de informatie waarmee onderscheid te maken valt.</p>
<p>Dat onderscheid is er wel degelijk. Achter het ene adres zit een bedrijf dat de mensen persoonlijk
kent en al jaren bestaat. Achter het andere zit een advertentiepagina waar iedereen die betaalt zijn
eigen tekst mag plaatsen, zonder dat er iemand meekijkt. Voor de klant is dat een verschil van dag en
nacht, en het is aan de buitenkant niet te zien.</p>

<h2>De vier vragen die het verschil maken</h2>
<ol class="steps">
<li><strong>Wie is de aanbieder</strong>Staat er een bedrijfsnaam op de site, met een adres of een
inschrijving? Is er een telefoonnummer waar iemand opneemt? Een adres zonder aanspreekbare partij is
geen adres.</li>
<li><strong>Staat het tarief er</strong>Een tarief dat pas na contact bekend wordt, is bijna altijd
hoger dan verwacht. Bij bureaus die per persoon een tarief vermelden, staat het bedrag vooraf vast.</li>
<li><strong>Wie krijgt de gegevens</strong>Bij een bureau blijven naam en nummer bij het bureau. Op een
advertentiesite gaan ze rechtstreeks naar een onbekende.</li>
<li><strong>Is er iemand aanspreekbaar</strong>Als een afspraak anders loopt dan afgesproken, is er dan
een partij die daar iets aan doet? Bij een portaal is dat antwoord nee.</li>
</ol>
<p><a href="/bureau-kiezen/">De volledige checklist voor het kiezen van een bureau</a>.</p>

<h2>Wat een afspraak kost</h2>
<p>Twee uur is bij vrijwel elk serieus bureau de minimale boeking. In het Nederlandse segment waar
persoonlijk geselecteerd wordt, ligt het tarief voor die eerste twee uur bij %s tussen ongeveer 500 en
650 euro, gemiddeld rond de 540 euro, inclusief btw. Reiskosten komen er apart bij en hangen af van de
afstand.</p>
<p>Er bestaan in deze markt allerlei toeslagen: voor stellen, voor chauffeurs, voor bepaalde tijden.
Bureaus die het bedrag beperkt willen houden, werken daar niet mee. Bij The Men's Company geldt geen
toeslag voor stellen M-V, wat het totaal bij een boeking voor twee merkbaar scheelt. Langere boekingen
liggen per uur lager.</p>
<p><a href="/kosten/">De volledige opbouw van de kosten</a>.</p>

<h2>Voor wie</h2>
<div class="tiles">
<div class="tile"><h3>Vrouwen</h3><p>Alleen boeken, voor het eerst of niet. Wat er vooraf besproken
wordt en wat het bureau daarin doet.</p><a href="/voor-vrouwen/">Voor vrouwen</a></div>
<div class="tile"><h3>Stellen M-V</h3><p>Twee mensen, mogelijk twee verschillende verwachtingen. De
voorbespreking is hier het belangrijkste onderdeel.</p><a href="/voor-stellen/">Voor stellen</a></div>
<div class="tile"><h3>Per regio</h3><p>Aanbod en reiskosten verschillen sterk per plaats. Zeven regio's
op een rij.</p><a href="/regio/">Regio's</a></div>
<div class="tile"><h3>Voorbeeldprofielen</h3><p>Acht uitgewerkte voorbeelden van wat een bureau over
iemand vermeldt.</p><a href="/voorbeeldprofielen/">Voorbeeldprofielen</a></div>
</div>

<h2>Wat deze site niet doet</h2>
<div class="warn">
<p><strong>1001 Escortadressen bemiddelt niet.</strong> Er is geen aanbod, geen agenda en geen
boekingsmogelijkheid. De profielen in het overzicht zijn nadrukkelijk voorbeelden; die personen bestaan
niet en zijn niet te boeken.</p>
<p>Er staan hier ook geen klantbeoordelingen. Een beoordeling zegt alleen iets als de partij die hem
publiceert hem kan koppelen aan een werkelijke boeking. Dat kan een bureau wel en deze site niet.</p>
</div>

<h2>Waar wel geboekt kan worden</h2>
<p>%s is een Nederlands bemiddelingsbureau dat sinds 2009 bestaat en zich richt op hetero
gezelschapsheren voor vrouwen en stellen M-V, met daarnaast een kleiner aanbod escort dames. Het bureau
werkt in Nederland en België en reist daarbuiten. Rechtstreeks kijken kan bij de %s en de %s, en de
werkwijze staat op de %s.</p>
<div class="cta">
<a class="btn" href="/boeken/">Zo verloopt een boeking</a>
<a class="btn line" href="/bureau-kiezen/">Waar op letten</a>
</div>

</div><aside>%s</aside></div></div></main>
""" % (ext(TMC, "The Men's Company"), ext(TMC, "The Men's Company"),
       ext(TMC_MANNEN, "gezelschapsheren van The Men's Company"),
       ext(TMC_VROUWEN, "escort dames van The Men's Company"),
       ext(TMC_WERKWIJZE, "pagina over de werkwijze"), aside_nl())

page("/", "Gigolo bureaus en escort bureaus vergelijken | 1001 Escortadressen",
     "Welke verschillen tussen gigolo bureaus en escort bureaus werkelijk tellen: aanbieder, "
     "tarief, gegevens en aanspreekbaarheid. Met kosten en regio's.",
     home, "nl", "/en/")

# ---------------------------------------------------------------- profielen

pitems = "".join(
    '<article class="pitem"><span class="flag">Voorbeeld</span><h3>%s</h3>'
    '<p class="m">%s, %s jaar, %s</p><p>%s</p>'
    '<a href="/voorbeeldprofielen/%s/">Voorbeeld bekijken</a></article>'
    % (p["naam"], "gezelschapsheer" if p["soort"] == "gigolo" else "escort",
       p["leeftijd"], p["plaats"], p["tag"], p["slug"]) for p in PROF)

artikel("/voorbeeldprofielen/", "Voorbeeldprofielen", "Acht profielen, uitgewerkt als voorbeeld",
        "Wat een bureau over iemand vermeldt, wat die gegevens betekenen en waar het misleidend wordt.",
        """
<div class="warn">
<p><strong>Niemand op deze pagina bestaat.</strong> Deze acht profielen zijn geschreven als voorbeeld.
Er is via 1001 Escortadressen niemand te boeken. Het doel is te laten zien welke informatie een bureau
geeft, welke informatie bij minder serieuze aanbieders ontbreekt, en hoe een profiel gelezen kan worden
voordat er contact wordt gelegd.</p>
<p>Werkelijke profielen met foto's, beoordelingen en tarieven per persoon staan bij bestaande bureaus,
bijvoorbeeld bij de %s en de %s.</p>
</div>

<h2>Wat er in een profiel hoort te staan</h2>
<p>Een bruikbaar profiel bevat vier dingen: harde gegevens zoals leeftijd, standplaats en lengte, een
beschrijving van karakter en aanpak, het werkgebied met de reiskosten die daarbij horen, en het tarief
voor de eerste twee uur. Bij bureaus staan daar beoordelingen van eerdere boekingen bij.</p>
<p>Wat ontbreekt zegt vaak meer. Geen standplaats betekent dat de reiskosten pas achteraf duidelijk
worden. Geen tarief betekent dat het bedrag onderhandelbaar is, en dat pakt zelden gunstig uit. Geen
enkele beschrijving van karakter wijst erop dat de partij achter de site de persoon niet kent.</p>

<h2>De acht voorbeelden</h2>
<div class="plist">%s</div>

<h2>Een profiel lezen zonder erin te trappen</h2>
<ul class="body">
<li>Zoek de foto's terug via een omgekeerde beeldzoekmachine. Komen ze op tientallen sites voor, dan is
er iets mis.</li>
<li>Vergelijk de standplaats met het werkgebied. Iemand die zegt overal in Nederland te werken zonder
standplaats te noemen, verbergt de reiskosten.</li>
<li>Let op wat er niet verkoopt. Een bureau dat de persoon kent, schrijft ook op dat iemand weinig
beschikbaar is of een bepaald type afspraak niet doet.</li>
<li>Beoordelingen zonder herkomst zijn geen beoordelingen. Bij een bureau horen ze aan een werkelijke
boeking gekoppeld te zijn.</li>
</ul>
""" % (ext(TMC_MANNEN, "gezelschapsheren van The Men's Company"),
       ext(TMC_VROUWEN, "escort dames van The Men's Company"), pitems),
        aside_nl(),
        "Voorbeeldprofielen gigolo en escort | 1001 Escortadressen",
        "Acht uitgewerkte voorbeeldprofielen en uitleg over hoe een profiel bij een bureau gelezen "
        "wordt. Geen bestaande personen en niemand is hier boekbaar.",
        "nl", "/en/example-profiles/")

for p in PROF:
    soort = "gezelschapsheer" if p["soort"] == "gigolo" else "escort"
    body = """
%s
<table class="t">
<tr><th>Soort profiel</th><td>%s</td></tr>
<tr><th>Leeftijd in dit voorbeeld</th><td>%s jaar</td></tr>
<tr><th>Standplaats</th><td>%s</td></tr>
<tr><th>Werkgebied</th><td>%s</td></tr>
<tr><th>Minimale boekingsduur</th><td>Twee uur, meer bij grotere reisafstand</td></tr>
<tr><th>Indicatie tarief</th><td>Binnen de bandbreedte voor de eerste twee uur in dit segment, ongeveer
500 tot 650 euro, reiskosten apart</td></tr>
</table>

<h2>Waarom een bureau zo'n profiel opneemt</h2>
<p>%s</p>

<h2>Wat de beschrijving betekent</h2>
<p>%s</p>

<h2>Waar op te letten</h2>
<p>%s</p>

<h2>Van voorbeeld naar werkelijke boeking</h2>
<p>Bij een bestaand bureau volgt na het kiezen van een profiel een aanvraag met datum, tijdstip en
plaats. Het bureau bevestigt de beschikbaarheid en legt de boeking pas vast na betaling van het vooruit
te betalen deel. Tot dat moment zit er niets vast. Die volgorde staat beschreven bij %s.</p>
<p><a href="/voorbeeldprofielen/">Terug naar alle voorbeelden</a></p>
""" % (FLAG_NL, soort, p["leeftijd"], p["plaats"], p["gebied"],
       p["wat"], p["betekent"], p["opletten"],
       ext(TMC_WERKWIJZE, "de werkwijze van The Men's Company"))
    artikel("/voorbeeldprofielen/%s/" % p["slug"], "Voorbeeldprofiel",
            "%s, %s jaar, %s" % (p["naam"], p["leeftijd"], p["plaats"]),
            p["tag"] + ". Uitgewerkt als voorbeeld van een profiel bij een bureau.",
            body, aside_nl(),
            "Voorbeeldprofiel %s uit %s | 1001 Escortadressen" % (p["naam"], p["plaats"]),
            "Voorbeeldprofiel van een %s uit %s. Laat zien wat een bureau vermeldt en hoe dat te lezen "
            "is. Geen bestaand persoon." % (soort, p["plaats"]),
            "nl", "/en/example-profiles/",
            crumb=[("Voorbeeldprofielen", "/voorbeeldprofielen/"), (p["naam"], "")])

# ---------------------------------------------------------------- bureau kiezen

artikel("/bureau-kiezen/", "Kiezen", "Waar op te letten bij een gigolo bureau of escort bureau",
        "Een checklist van elf punten, van bedrijfsgegevens tot de manier waarop vragen beantwoord "
        "worden.",
        """
<p>Het verschil tussen een serieus bureau en een willekeurige website is aan de vormgeving niet af te
lezen. Onderstaande punten zijn wel te controleren, en samen geven ze een betrouwbaar beeld. Wie er
drie of meer negatief scoort, kan beter verder kijken.</p>

<h2>Voordat er contact is</h2>
<ol class="body">
<li><strong>Bedrijfsgegevens.</strong> Staat er een bedrijfsnaam, een rechtsvorm en liefst een
inschrijving? Een bureau dat al jaren bestaat, heeft daar geen moeite mee.</li>
<li><strong>Hoe lang het bestaat.</strong> Deze markt kent veel sites die een jaar meegaan. Een bureau
dat sinds 2009 bestaat, zoals %s, heeft een reputatie te verliezen.</li>
<li><strong>Tarief zichtbaar.</strong> Staat het bedrag voor de eerste twee uur per persoon vermeld, of
moet er eerst contact zijn? Het eerste geeft zekerheid, het tweede kost die.</li>
<li><strong>Standplaats per profiel.</strong> Zonder standplaats zijn de reiskosten niet in te
schatten.</li>
<li><strong>Geen account nodig.</strong> Een site die eerst registratie eist voordat er iets te zien is,
verzamelt gegevens die niet nodig zijn.</li>
<li><strong>Foto's die alleen daar staan.</strong> Via een omgekeerde beeldzoekmachine is binnen een
minuut te zien of dezelfde foto's op tientallen andere sites voorkomen.</li>
</ol>

<h2>Bij het eerste contact</h2>
<ol class="body" start="7">
<li><strong>Bereikbaarheid.</strong> Neemt er iemand op, of loopt alles via een formulier? Een bureau
dat 's avonds bereikbaar is, past bij de tijden waarop dit werk plaatsvindt.</li>
<li><strong>Vragen terug.</strong> Een goed bureau vraagt naar de aanleiding, of het een eerste keer is,
en of het om een persoon alleen of een stel gaat. Wie meteen een boeking krijgt aangeboden zonder een
vraag te stellen, praat met een verkoper.</li>
<li><strong>Totaalbedrag op verzoek.</strong> Tarief plus reiskosten plus eventuele toeslagen, in één
bedrag, voordat er iets vastligt. Dat hoort een bureau zonder aarzeling te geven.</li>
<li><strong>Duidelijkheid over gegevens.</strong> Wat gaat er naar de gezelschapsheer of escort, en wat
blijft bij het bureau? Het antwoord hoort te zijn: alleen plaats en tijdstip gaan door.</li>
<li><strong>Veiligheid.</strong> Wordt er zonder aarzeling gezegd dat er safe sex only geldt en dat er
periodiek getest wordt? Een aanbieder die daarover onderhandelt, valt af.</li>
</ol>

<div class="warn">
<p><strong>Rode vlaggen.</strong> Aandringen op contant vooruitbetalen zonder bevestiging, geen vaste
standplaats, geen tarief, een telefoonnummer dat nooit wordt opgenomen, en foto's die elders ook
voorkomen. Bij twee of meer van deze punten is niet boeken de verstandigste keuze.</p>
</div>

<h2>Waarom een bureau iets kost</h2>
<p>Bemiddeling is niet gratis en dat is ook logisch. Het vooruit betaalde deel dekt de selectie, de
agenda, het overleg vooraf en het feit dat er een aanspreekbare partij is. Op een advertentiesite
ontbreekt dat allemaal, en betaalt de klant alleen de aanbieder. Dat verschil in prijs is het verschil
in wat er geleverd wordt.</p>
<p>Bureaus die het bereik willen houden, beperken het aantal posten. Tarief plus reiskosten, zonder
toeslagen, is de opzet die het meest voorkomt bij bureaus die serieus werken. Zie de %s.</p>
""" % (ext(TMC, "The Men's Company"), ext(TMC_TARIEVEN, "tarievenpagina van The Men's Company")),
        aside_nl(),
        "Gigolo bureau kiezen: checklist van elf punten | 1001 Escortadressen",
        "Elf controleerbare punten waarmee een serieus gigolo bureau of escort bureau te onderscheiden "
        "is van een willekeurige advertentiesite.",
        "nl", "/en/choosing-an-agency/")

artikel("/bureau-of-advertentiesite/", "Verschil", "Bemiddelingsbureau of advertentiesite",
        "Twee modellen die er hetzelfde uitzien en volstrekt anders werken.",
        """
<p>Vrijwel alle adressen in deze markt vallen in een van twee categorieën. Het verschil bepaalt wat er
met gegevens gebeurt, wie er verantwoordelijk is als iets misgaat, en of de foto's kloppen.</p>

<table class="t">
<tr><th style="width:30%%">&nbsp;</th><th>Bemiddelingsbureau</th><th>Advertentiesite</th></tr>
<tr><th>Selectie</th><td>Persoonlijke intake, alleen wie aan de eisen voldoet krijgt een profiel</td>
<td>Iedereen die betaalt, geen controle</td></tr>
<tr><th>Verdienmodel</th><td>Vergoeding per boeking, dus belang bij tevreden klanten</td>
<td>Vergoeding per advertentie, ongeacht wat er daarna gebeurt</td></tr>
<tr><th>Contact</th><td>Loopt via het bureau</td><td>Rechtstreeks met de aanbieder</td></tr>
<tr><th>Gegevens</th><td>Blijven bij het bureau, alleen plaats en tijd gaan door</td>
<td>Gaan volledig naar een onbekende</td></tr>
<tr><th>Foto's</th><td>Gecontroleerd, horen bij de persoon</td><td>Niet gecontroleerd</td></tr>
<tr><th>Tarief</th><td>Vooraf vermeld per persoon</td><td>Vaak pas na contact</td></tr>
<tr><th>Als iets misgaat</th><td>Aanspreekbare partij</td><td>Geen partij</td></tr>
</table>

<h2>Waarom het onderscheid niet zichtbaar is</h2>
<p>Advertentiesites presenteren zich vaak als bureau. Ze gebruiken dezelfde woorden, tonen dezelfde
soort profielen en schrijven over selectie die er niet is. Het onderscheid is alleen te maken door door
te vragen: wie is de aanbieder, staat het tarief er, en wie krijgt de contactgegevens.</p>
<p>Er is niets mis met een advertentiesite als de bezoeker weet wat het is. Het probleem ontstaat
wanneer iemand denkt met een bureau te maken te hebben, met de zekerheden die daarbij horen, en dat
achteraf niet zo blijkt te zijn.</p>

<h2>Een derde categorie</h2>
<p>Naast bureaus en portalen bestaan er sites die geen van beide zijn: informatiesites die uitleggen hoe
de markt werkt en verwijzen naar bureaus. Deze site is er daar een van. Het is belangrijk dat zo'n site
dat ook zegt, want een informatiesite die zich voordoet als bureau is even misleidend als een portaal
dat hetzelfde doet.</p>
<p>1001 Escortadressen bemiddelt niet en heeft geen aanbod. Voor het werkelijke boeken verwijst de site
naar %s, met de %s als startpunt.</p>
""" % (ext(TMC, "The Men's Company"), ext(TMC_BOEKEN, "boekingspagina")),
        aside_nl(),
        "Bemiddelingsbureau of advertentiesite | 1001 Escortadressen",
        "Het verschil tussen een escort bureau en een advertentiesite: selectie, verdienmodel, "
        "gegevens, foto's en aanspreekbaarheid, naast elkaar gezet.",
        "nl", "/en/choosing-an-agency/")

artikel("/kosten/", "Kosten", "Wat een boeking kost, post voor post",
        "Tarief, reiskosten, minimumduur, toeslagen en de verdeling tussen vooruitbetaling en contant.",
        """
<h2>De basis: twee uur</h2>
<p>Twee uur is bij vrijwel elk bureau de kleinste boeking. Korter komt niet voor, omdat de reistijd dan
niet in verhouding staat tot de afspraak. Voor die eerste twee uur ligt het tarief bij %s tussen
ongeveer 500 en 650 euro, met een gemiddelde rond de 540 euro. Btw zit erbij in.</p>
<p>Dat het bedrag per persoon verschilt heeft praktische redenen: beschikbaarheid, ervaring en hoe vaak
iemand gevraagd wordt. Een hoger bedrag betekent niet dat de afspraak beter verloopt. Voor de meeste
mensen weegt de match in karakter zwaarder dan honderd euro verschil.</p>

<h2>Reiskosten</h2>
<p>Reiskosten staan los van het tarief en zijn de post die het vaakst wordt vergeten. Ze hangen af van
de afstand tussen de standplaats en de plaats van de afspraak. Wie in Groningen boekt en iemand kiest
met standplaats Maastricht, betaalt dat verschil terug. Kiezen binnen de eigen regio scheelt merkbaar,
en daarvoor staat de standplaats in het profiel.</p>
<p>Bij grotere afstanden loopt ook de minimumduur op. Een boeking van twee uur op drie uur reisafstand
wordt door de meeste bureaus niet aangenomen.</p>

<h2>Langere boekingen</h2>
<p>Vanaf ongeveer vijf uur daalt het uurtarief. Een hele avond of een nacht komt daardoor per uur lager
uit dan twee uur. Bij afspraken van meerdere dagen wordt per dag gerekend en horen reis, verblijf en
maaltijden er los bij, vooraf op papier.</p>

<h2>Toeslagen</h2>
<p>In deze markt bestaan toeslagen voor stellen, voor chauffeurs, voor late uren en voor bepaalde
locaties. Ze zijn niet altijd zichtbaar voordat er contact is. Vragen naar het totaalbedrag inclusief
alles is daarom de snelste manier om te weten waar iemand aan toe is. %s werkt niet met een
koppeltoeslag en niet met chauffeurs, waardoor het bedrag beperkt blijft tot tarief plus reiskosten.</p>

<table class="t">
<tr><th>Minimale duur</th><td>Twee uur, meer bij grotere reisafstand</td></tr>
<tr><th>Eerste twee uur</th><td>Ongeveer 500 tot 650 euro, gemiddeld rond 540 euro, inclusief btw</td></tr>
<tr><th>Vanaf vijf uur</th><td>Lager uurtarief</td></tr>
<tr><th>Reiskosten</th><td>Apart, naar afstand</td></tr>
<tr><th>Toeslag stellen M-V</th><td>Geen, bij The Men's Company</td></tr>
<tr><th>Vooruit</th><td>Bemiddelingsdeel, meestal binnen 24 uur</td></tr>
<tr><th>Ter plekke</th><td>Restant contant bij aanvang</td></tr>
</table>

<h2>Hoe het bedrag lager uitvalt</h2>
<ul class="body">
<li>Kies iemand met een standplaats in de eigen regio. Dat drukt de reiskosten het meest.</li>
<li>Boek doordeweeks in plaats van in het weekend, want dan is de keuze groter en hoeft er niet op
beschikbaarheid te worden gestuurd.</li>
<li>Vraag ruim vooruit aan. Wie kan kiezen, kan ook op tarief kiezen.</li>
<li>Overweeg een langere boeking als het toch een hele avond wordt. Per uur valt dat lager uit dan twee
keer twee uur.</li>
</ul>
<p>De volledige en bindende opbouw staat bij het bureau zelf: %s.</p>
""" % (ext(TMC, "The Men's Company"), ext(TMC, "The Men's Company"),
       ext(TMC_TARIEVEN, "tarievenpagina van The Men's Company")),
        aside_nl(),
        "Kosten van een gigolo of escort boeking | 1001 Escortadressen",
        "Tarief voor twee uur, reiskosten, toeslagen, langere boekingen en de verdeling tussen "
        "vooruitbetaling en contante betaling.",
        "nl", "/en/costs/")

artikel("/boeken/", "Werkwijze", "Boeken, stap voor stap",
        "Van eerste bericht tot afspraak, met de punten waar het in de praktijk misgaat.",
        """
<ol class="steps">
<li><strong>Oriënteren zonder contact</strong>Bij een bureau dat serieus werkt staat alles wat nodig is
voor een eerste keuze al op de site: profielen, standplaats, werkgebied, tarief en beoordelingen. Een
account aanmaken hoort niet nodig te zijn.</li>
<li><strong>Aanvraag met datum, tijd en plaats</strong>Drie dingen volstaan: wie, wanneer en waar. Het
exacte adres is nog niet aan de orde. Contact loopt via e-mail, telefoon, sms, WhatsApp of Telegram, en
bellen met een afgeschermd nummer hoort gewoon te kunnen.</li>
<li><strong>Overleg over de invulling</strong>De stap die het vaakst wordt overgeslagen en de meeste
teleurstellingen voorkomt. Wat is de aanleiding, is het een eerste keer, gaat het om een persoon alleen
of om een stel, en wat is er wel en niet gewenst.</li>
<li><strong>Bevestiging en betaling</strong>Een deel vooruit aan het bureau, meestal binnen 24 uur, en
het restant contant bij aanvang. Het vooruitbetaalde deel legt de boeking vast. Tot dat moment zit er
niets vast.</li>
<li><strong>De afspraak</strong>Thuis of in een hotel, met een vooraf vastgelegde duur. Verlengen kan
meestal ter plekke in overleg met het bureau, tegen het geldende uurtarief.</li>
</ol>

<h2>Hoe ver vooruit</h2>
<p>Voor een doordeweekse avond lukt enkele dagen vooruit meestal. Weekenden zitten bij de bekendere
bureaus weken vooruit vol, en rond feestdagen nog verder. Een aanvraag voor dezelfde avond lukt soms,
maar dan is de keuze beperkt tot wie ruimte heeft.</p>

<h2>Waar het misgaat</h2>
<div class="warn">
<p><strong>Drie terugkerende problemen.</strong> Te laat aanvragen, waardoor er nauwelijks keuze is.
Onduidelijkheid vooraf over wat er wel en niet gebeurt. En reiskosten die pas achteraf ter sprake komen.
Alle drie zijn te voorkomen door bij de aanvraag meteen naar het totaalbedrag inclusief reiskosten te
vragen en de invulling expliciet te bespreken.</p>
</div>

<h2>Betaling</h2>
<p>De splitsing tussen vooruit en contant is in deze markt gebruikelijk en beschermt beide kanten. Het
vooruitbetaalde deel is de vergoeding van het bureau en maakt de boeking hard. Het contante deel gaat
rechtstreeks naar de gezelschapsheer of escort bij aanvang, zodat er tijdens de afspraak niet over geld
gepraat hoeft te worden. De mogelijkheden staan op de %s.</p>

<h2>Aanvragen</h2>
<p>1001 Escortadressen neemt geen boekingen aan. Een aanvraag indienen kan bij %s, via de %s of de %s.</p>
""" % (ext(TMC_BETALEN, "pagina over betaalmogelijkheden van The Men's Company"),
       ext(TMC, "The Men's Company"), ext(TMC_BOEKEN, "boekingspagina"),
       ext(TMC_CONTACT, "contactpagina")),
        aside_nl(),
        "Gigolo of escort boeken, stap voor stap | 1001 Escortadressen",
        "De vijf stappen van een boeking bij een bureau, hoe ver vooruit een aanvraag moet en waar het "
        "in de praktijk misgaat.",
        "nl", "/en/booking/")

artikel("/discretie/", "Privacy", "Discretie en privacy",
        "Waar gegevens blijven, hoe anoniem contact werkt en wat een bureau daarin hoort te doen.",
        """
<h2>De kern</h2>
<p>Van alle vragen die bureaus krijgen gaat het merendeel over privacy. De kern is eenvoudig: gegevens
blijven bij het bureau, de gezelschapsheer of escort krijgt alleen de plaats en het tijdstip, en na de
boeking wordt niets bewaard dat niet bewaard hoeft te worden. Een bureau dat daar geen helder antwoord
op geeft, valt daarmee af.</p>

<h2>Anoniem contact</h2>
<p>Bellen met een afgeschermd nummer hoort te kunnen. Een e-mailadres dat niet naar iemand te herleiden
is eveneens. Een site die eerst een account eist voordat er iets te zien is, verzamelt gegevens die voor
een eerste vraag niet nodig zijn. Telegram wordt door een deel van de bureaus als voorkeurskanaal
aangeboden omdat het minder sporen achterlaat dan sms.</p>

<h2>Het verschil met een advertentiesite</h2>
<p>Op een portaal loopt het contact rechtstreeks. Telefoonnummer, e-mailadres en uiteindelijk een adres
komen bij iemand terecht die niemand heeft gecontroleerd, en er is geen partij die daar iets over te
zeggen heeft. Bij een bureau zit er een partij tussen die daar wel over gaat. Dat is het belangrijkste
praktische verschil tussen de twee modellen.</p>

<h2>Bij de afspraak zelf</h2>
<p>In een hotel is het praktisch om vooraf af te spreken hoe de gezelschapsheer of escort binnenkomt en
of er contact met de receptie nodig is. Thuis speelt vooral het tijdstip van aankomen en vertrekken.
Bureaus met ervaring bespreken dit uit zichzelf. %s beschrijft het beleid rond gegevens op de eigen
site.</p>

<h2>Deze site</h2>
<p>1001 Escortadressen verzamelt geen gegevens van bezoekers. Er is geen contactformulier, geen account,
geen analysesoftware en geen advertentienetwerk. Wie mailt naar <a href="mailto:%s">%s</a> deelt alleen
wat in dat bericht staat. Meer in de <a href="/privacyverklaring/">privacyverklaring</a> en het
<a href="/cookiebeleid/">cookiebeleid</a>.</p>
""" % (ext(TMC, "The Men's Company"), MAIL, MAIL),
        aside_nl(),
        "Discretie en privacy bij escort boeken | 1001 Escortadressen",
        "Waar persoonsgegevens blijven bij een bureau, hoe anoniem contact werkt en wat het verschil "
        "is met een advertentiesite.",
        "nl", "/en/privacy-and-discretion/")

artikel("/voor-vrouwen/", "Doelgroep", "Een gigolo boeken als vrouw",
        "Wat er vooraf besproken wordt, wat een bureau daarin doet en wat een eerste keer anders maakt.",
        """
<h2>De eerste keer</h2>
<p>Het grootste deel van de aanvragen bij gigolo bureaus komt van vrouwen die dit niet eerder hebben
gedaan. De aarzeling zit zelden in het geld en bijna altijd in de onzekerheid: wie staat er straks voor
de deur, hoe begint zo'n avond, en wat gebeurt er als het toch niet klikt.</p>
<p>Daarvoor is het gesprek vooraf bedoeld. Een bureau dat de mensen kent, kan uitleggen hoe iemand is in
plaats van hoe hij eruitziet, en kan een keuze voorstellen die past bij wat er gevraagd wordt. Dat is
het onderdeel dat op een advertentiesite volledig ontbreekt.</p>

<h2>Wat er besproken hoort te worden</h2>
<ul class="body">
<li>De aanleiding, en of het om een eerste keer gaat.</li>
<li>Hoe een afspraak begint. Een uur praten voordat er iets anders gebeurt is een normale wens.</li>
<li>Wat er wel en niet gewenst is, in duidelijke woorden.</li>
<li>Wat er gebeurt als iemand tijdens de afspraak van gedachten verandert.</li>
<li>Waar de afspraak plaatsvindt en hoe de gezelschapsheer aankomt.</li>
</ul>

<h2>Een bijzondere aanleiding</h2>
<p>Een deel van de aanvragen komt van vrouwen met een specifieke reden: eerdere vervelende ervaringen,
een lange periode zonder intimiteit, of een situatie waarin het in de eigen relatie niet mogelijk is.
Bureaus met ervaring vragen daarnaar en stemmen het advies erop af. %s beschrijft die mogelijkheid
expliciet en werkt daarbij samen met therapeuten uit het eigen netwerk.</p>

<h2>Wat het kost</h2>
<p>De minimale boeking is twee uur, met een tarief dat in dit segment tussen ongeveer 500 en 650 euro
ligt en reiskosten die er apart bij komen. Voor een eerste keer kiezen veel vrouwen bewust voor twee uur
in plaats van een hele avond, en dat is een prima manier om te beginnen. <a href="/kosten/">De volledige
opbouw</a>.</p>

<h2>Veiligheid</h2>
<p>Safe sex only zonder uitzondering, periodieke medische controle, en een gezelschapsheer die vertrekt
op het afgesproken moment. Dat zijn geen extra's maar de basis. Een aanbieder die daarover
onderhandelt, is om die reden al geen goede keuze.</p>
<p>Aanvragen kan bij %s, via de %s.</p>
""" % (ext(TMC, "The Men's Company"), ext(TMC, "The Men's Company"),
       ext(TMC_MANNEN, "profielen van de gezelschapsheren")),
        aside_nl(),
        "Een gigolo boeken als vrouw | 1001 Escortadressen",
        "Wat er vooraf besproken wordt bij het boeken van een gigolo, wat een eerste keer anders maakt "
        "en welke rol het bureau daarin speelt.",
        "nl", "/en/for-women/")

artikel("/voor-stellen/", "Doelgroep", "Boeken als stel M-V",
        "Twee mensen, mogelijk twee verschillende verwachtingen. De voorbespreking is hier het "
        "belangrijkste deel.",
        """
<h2>Waarom stellen anders zijn dan een enkele boeking</h2>
<p>Bij een boeking voor twee spelen er twee verwachtingen mee, en die lopen vaker uiteen dan beide
partners denken. De vrouw wil misschien iets anders dan de man aanneemt, of andersom. Een bureau dat
ervaring heeft met stellen, vraagt daarom liefst met beide partners te spreken voordat er iets wordt
vastgelegd.</p>

<h2>De vragen die vooraf beantwoord horen te zijn</h2>
<ol class="body">
<li>Wie neemt het initiatief tijdens de afspraak, en wie bepaalt het tempo.</li>
<li>Hoe actief doet de partner mee, en wat gebeurt er als hij liever toekijkt.</li>
<li>Is er contact tussen de gezelschapsheer en de man, of niet.</li>
<li>Wat gebeurt er als een van beiden tussentijds wil stoppen.</li>
<li>Waar de afspraak plaatsvindt en hoe de avond begint.</li>
</ol>
<p>Deze vragen klinken zakelijk, en precies dat is de bedoeling. Een afspraak die vooraf duidelijk is,
verloopt ontspannener dan een afspraak waarin alles nog moet blijken.</p>

<h2>Een trio met een escort dame</h2>
<p>De omgekeerde variant komt ook voor: een stel dat een escort vrouw boekt. Daarvoor gelden dezelfde
regels, met als aandachtspunt dat het contact tussen de beide vrouwen vooraf besproken hoort te zijn. Een
bureau dat alleen met de aanvrager praat, slaat een stap over. Het kleinere aanbod escort dames van
The Men's Company is te vinden bij de %s.</p>

<h2>Toeslagen</h2>
<p>In deze markt rekenen veel aanbieders een koppeltoeslag. Dat is een reële post die het bedrag flink
kan verhogen, en het loont om er vooraf naar te vragen. %s rekent die toeslag niet, waardoor het bedrag
voor een stel gelijk is aan dat voor een enkele boeking, plus reiskosten.</p>

<h2>Wat een goede match bepaalt</h2>
<p>Bij stellen weegt karakter zwaarder dan bij een enkele boeking. Iemand die aanvoelt wanneer hij
initiatief moet nemen en wanneer juist niet, maakt het verschil tussen een geslaagde avond en een
ongemakkelijke. Bureaus die de mensen persoonlijk kennen kunnen daar gericht in adviseren, en dat is
precies waarvoor de bemiddeling betaald wordt. Zie de %s.</p>
""" % (ext(TMC_VROUWEN, "escort dames"), ext(TMC, "The Men's Company"),
       ext(TMC_MOGELIJK, "pagina over de mogelijkheden")),
        aside_nl(),
        "Als stel M-V een gigolo of escort boeken | 1001 Escortadressen",
        "Wat een stel vooraf hoort af te spreken bij een trio, hoe de rolverdeling besproken wordt en "
        "welke toeslagen er kunnen gelden.",
        "nl", "/en/for-couples/")

# ---------------------------------------------------------------- regio's

REGIO = [
    ("amsterdam", "Amsterdam", "Het grootste aanbod en de kortste reistijden",
     ("Amsterdam heeft het breedste aanbod van Nederland, zowel gezelschapsheren als escort dames. "
      "Voor vrijwel elke datum is er keuze uit meerdere profielen binnen een half uur reisafstand, wat "
      "de reiskosten beperkt houdt."),
     ("Hotels in Amsterdam staan bezoek op de kamer vrijwel overal toe, en de stad is voor iemand uit "
      "Utrecht of Haarlem snel bereikbaar. Dat maakt een boeking op korte termijn hier vaker mogelijk "
      "dan elders. In het weekend is de vraag wel het hoogst, dus vroeg aanvragen blijft verstandig."),
     "https://www.gigolo-services.com/gigolo-amsterdam/", "gigolopagina voor Amsterdam"),
    ("rotterdam", "Rotterdam", "Ruim aanbod, korte lijnen naar Brabant en Zeeland",
     ("Rotterdam heeft na Amsterdam het ruimste aanbod. Een deel van de profielen met standplaats "
      "Rotterdam bedient ook Dordrecht, Breda en de Zeeuwse kust, wat voor die plaatsen in de "
      "reiskosten scheelt."),
     ("De stad is vanuit Den Haag en Utrecht binnen een half uur bereikbaar, waardoor het aanbod in de "
      "praktijk groter is dan de profielen met standplaats Rotterdam alleen. Voor afspraken in "
      "hotelketens rond de ring is bezoek op de kamer doorgaans geen probleem."), TMC_MANNEN,
     "profielen van de gezelschapsheren"),
    ("den-haag", "Den Haag", "Aanbod voor stad en kust",
     ("Den Haag en Scheveningen worden bediend vanuit de eigen stad en vanuit Rotterdam en Leiden. Het "
      "aanbod is ruim, met relatief veel profielen die zich op gezelschap en diners richten."),
     ("Voor afspraken aan de kust in het hoogseizoen is vroeg aanvragen belangrijker dan in de stad "
      "zelf, omdat hotels dan vol zitten en de agenda's mee vollopen."), TMC_MANNEN,
     "profielen van de gezelschapsheren"),
    ("utrecht", "Utrecht", "Centraal, en daardoor vanuit alle richtingen bereikbaar",
     ("Utrecht ligt centraal genoeg om vanuit vrijwel elke standplaats binnen een uur bereikbaar te "
      "zijn. Daardoor is de keuze hier groter dan het aantal profielen met standplaats Utrecht doet "
      "vermoeden."),
     ("Die centrale ligging houdt de reiskosten laag, ook bij een keuze voor iemand uit Amsterdam, "
      "Arnhem of Den Bosch. Voor wie op tarief wil kiezen in plaats van op afstand, is dat een "
      "voordeel."), TMC_MANNEN, "profielen van de gezelschapsheren"),
    ("eindhoven", "Eindhoven", "Brabant, met korte lijnen naar Vlaanderen",
     ("Eindhoven en omgeving worden bediend vanuit Brabantse standplaatsen en vanuit Antwerpen. Voor "
      "Vlaamse profielen is Eindhoven soms sneller bereikbaar dan vanuit de Randstad."),
     ("Het aanbod is kleiner dan in de Randstad, wat betekent dat vroeg aanvragen hier meer verschil "
      "maakt. Voor een boeking in het weekend is enkele weken vooruit geen overdreven termijn."),
     TMC_MANNEN, "profielen van de gezelschapsheren"),
    ("groningen", "Groningen", "Noord-Nederland, met langere reisafstanden",
     ("Het noorden heeft het dunste aanbod van Nederland. Er zijn profielen met een noordelijke "
      "standplaats, maar het aantal is beperkt, en voor een deel van de aanvragen komt iemand uit "
      "Overijssel of de Randstad."),
     ("Dat betekent hogere reiskosten en een langere minimale boekingsduur. Wie in Groningen, "
      "Leeuwarden of Assen boekt, doet er goed aan expliciet naar het totaalbedrag inclusief reiskosten "
      "te vragen voordat er iets wordt vastgelegd."), TMC_MANNEN, "profielen van de gezelschapsheren"),
    ("antwerpen", "Antwerpen", "België, met bediening aan beide kanten van de grens",
     ("Antwerpen wordt bediend vanuit Belgische standplaatsen en vanuit Brabant. Voor Breda, Tilburg en "
      "Eindhoven is een Antwerpse standplaats vaak de kortste route, en andersom geldt hetzelfde."),
     ("De regels rond sekswerk verschillen tussen Nederland en België. Een bureau dat in beide landen "
      "werkt hoort te weten wat waar geldt. Tarieven worden bij Nederlandse bureaus inclusief btw "
      "genoemd, zodat het bedrag over de grens niet verandert."), TMC_MANNEN,
     "profielen van de gezelschapsheren"),
]

tiles = "".join('<div class="tile"><h3>%s</h3><p>%s</p><a href="/regio/%s/">%s</a></div>'
                % (naam, sub, slug, naam) for slug, naam, sub, _, _, _, _ in REGIO)

artikel("/regio/", "Regio's", "Aanbod en reiskosten per regio",
        "Waar het aanbod ruim is, waar het dun is, en wat dat betekent voor de reiskosten en de "
        "aanvraagtermijn.",
        """
<p>Het aanbod van gezelschapsheren en escort dames is niet gelijk verdeeld over het land. In de Randstad
is er voor bijna elke datum keuze, in het noorden en in Zeeland een stuk minder. Dat werkt op twee
manieren door in het eindbedrag: via de reiskosten, en via de minimale boekingsduur die bij grotere
afstanden oploopt.</p>
<p>Praktisch komt het hierop neer. Wie in de Randstad boekt, kan kiezen op karakter en op tarief. Wie
daarbuiten boekt, kiest eerst op beschikbaarheid en reisafstand, en pas daarna op de rest. In beide
gevallen helpt het om ruim vooruit aan te vragen.</p>

<div class="tiles">%s</div>

<h2>Wat de standplaats in een profiel betekent</h2>
<p>De standplaats is het adres van waaruit iemand vertrekt, en dus de basis voor de reiskosten. Een
profiel zonder standplaats maakt die kosten onvoorspelbaar, en dat is een reden om door te vragen. Bij
bureaus staat de standplaats standaard vermeld, zoals te zien is bij de %s.</p>
""" % (tiles, ext(TMC_MANNEN, "gezelschapsheren van The Men's Company")),
        aside_nl(),
        "Escort en gigolo per regio in Nederland en België | 1001 Escortadressen",
        "Per regio: hoe ruim het aanbod is, wat dat betekent voor de reiskosten en hoe ver vooruit een "
        "aanvraag gedaan moet worden.",
        "nl", "/en/regions/")

for slug, naam, sub, p1, p2, url, anchor in REGIO:
    body = """
<h2>Het aanbod in %s</h2>
<p>%s</p>
<p>%s</p>

<h2>Kosten in deze regio</h2>
<p>Het tarief voor de eerste twee uur is niet regio-afhankelijk en ligt in dit segment tussen ongeveer
500 en 650 euro. Wat wel verschilt zijn de reiskosten en, bij grotere afstanden, de minimale
boekingsduur. Kiezen voor een profiel met een standplaats in of dicht bij %s is daarmee de
eenvoudigste manier om het totaal beperkt te houden. <a href="/kosten/">Volledige opbouw van de
kosten</a>.</p>

<h2>Praktisch</h2>
<ul class="body">
<li>Vraag bij de aanvraag meteen naar het totaalbedrag inclusief reiskosten.</li>
<li>Controleer bij een hotelboeking of bezoek op de kamer is toegestaan.</li>
<li>Vraag ruim vooruit aan, zeker voor het weekend.</li>
<li>Bekijk de standplaats in het profiel, niet alleen het opgegeven werkgebied.</li>
</ul>

<h2>Boeken in %s</h2>
<p>1001 Escortadressen bemiddelt niet. Voor een aanvraag in deze regio: %s, met de %s als startpunt en
de %s voor het indienen van een aanvraag.</p>
""" % (naam, p1, p2, naam, naam, ext(TMC, "The Men's Company"), ext(url, anchor),
       ext(TMC_BOEKEN, "boekingspagina"))
    artikel("/regio/%s/" % slug, "Regio", "Gigolo en escort in %s" % naam, sub + ".",
            body, aside_nl(),
            "Gigolo en escort in %s: aanbod en kosten | 1001 Escortadressen" % naam,
            "Aanbod, reiskosten, aanvraagtermijn en praktische punten voor een boeking in %s en "
            "omgeving." % naam,
            "nl", "/en/regions/", crumb=[("Regio's", "/regio/"), (naam, "")])

# ---------------------------------------------------------------- over, vragen, contact

artikel("/over/", "Over deze site", "Over 1001 Escortadressen",
        "Wat de site doet, wat de site niet doet, en hoe de verwijzingen tot stand komen.",
        """
<h2>Aanleiding</h2>
<p>De naam verwijst naar het probleem dat deze site probeert op te lossen. Er zijn duizend adressen en
er is geen manier om ze uit elkaar te houden. Dezelfde foto's, dezelfde teksten, dezelfde beloften, en
achter de ene site een bedrijf dat al vijftien jaar bestaat en achter de andere een advertentiepagina
zonder toezicht.</p>
<p>1001 Escortadressen legt uit welke verschillen er werkelijk toe doen en hoe die te controleren zijn.
In gewone taal, zonder verkooppraat, en met bedragen die kloppen met wat er in deze markt gangbaar is.</p>

<h2>Wat de site niet is</h2>
<p>Geen bureau, geen aanbod, geen agenda en geen bemiddeling. De profielen in het overzicht zijn
voorbeelden, geschreven om te laten zien welke informatie een bureau vermeldt. Die personen bestaan
niet en zijn niet te boeken. Er staan hier ook geen klantbeoordelingen, omdat een beoordeling alleen
betekenis heeft als de partij die hem plaatst hem aan een werkelijke boeking kan koppelen.</p>

<h2>De verwijzing naar The Men's Company</h2>
<p>Voor het werkelijke boeken verwijst deze site naar %s, een Nederlandse onderneming die sinds 2009
bestaat en zich richt op hetero gezelschapsheren voor vrouwen en stellen M-V, met daarnaast een kleiner
aanbod escort dames.</p>
<p>De redenen zijn praktisch en staan los van vormgeving of reclame. Het bureau selecteert persoonlijk
in plaats van advertenties te verkopen. De tarieven staan per persoon vermeld, zodat het bedrag vooraf
vaststaat. Er geldt geen toeslag voor stellen M-V en er wordt niet met chauffeurs gewerkt, wat het
aantal posten beperkt houdt. En de gegevens van de klant gaan niet naar de gezelschapsheer, wat precies
het punt is waarop advertentieportalen tekortschieten.</p>
<p>De verwijzingen op deze site zijn gemarkeerd als nofollow. Wie eerst zelf wil rondkijken: de %s, de
%s en de %s.</p>

<h2>Actualiteit</h2>
<p>Tarieven en voorwaarden veranderen. De bedragen op deze site zijn indicaties van wat er in dit
segment gebruikelijk is. Wat een boeking werkelijk kost staat bij het bureau, en alleen daar is het
bindend: de %s.</p>

<h2>Contact</h2>
<p>Opmerkingen over de inhoud van deze site kunnen naar <a href="mailto:%s">%s</a>. Vragen over
beschikbaarheid of een concrete boeking horen bij een bureau.</p>
""" % (ext(TMC, "The Men's Company"), ext(TMC_MANNEN, "gezelschapsheren"),
       ext(TMC_VROUWEN, "escort dames"), ext(TMC_WERKWIJZE, "werkwijze"),
       ext(TMC_TARIEVEN, "tarievenpagina van The Men's Company"), MAIL, MAIL),
        aside_nl(),
        "Over 1001 Escortadressen | wie er achter deze site zit",
        "1001 Escortadressen legt uit hoe gigolo bureaus en escort bureaus werken. Geen eigen aanbod, "
        "geen bemiddeling, wel uitleg over kosten, keuze en privacy.",
        "nl", "/en/about/")

VRAGEN = [
    ("Kan er via deze site geboekt worden?",
     "Nee. 1001 Escortadressen bemiddelt niet en heeft geen aanbod. De site legt uit hoe de markt werkt "
     "en verwijst voor boekingen naar een bestaand bureau."),
    ("Bestaan de personen in de voorbeeldprofielen?",
     "Nee. Het zijn voorbeelden die laten zien wat een bureau over iemand vermeldt. Niemand daarvan is "
     "te boeken."),
    ("Wat kost twee uur?",
     "In dit segment ongeveer 500 tot 650 euro, gemiddeld rond 540 euro, inclusief btw. Reiskosten "
     "komen er apart bij."),
    ("Waarom verschilt het tarief per persoon?",
     "Door beschikbaarheid, ervaring en hoe vaak iemand gevraagd wordt. Een hoger tarief zegt niets "
     "over hoe de afspraak verloopt."),
    ("Wordt er een toeslag gerekend voor stellen?",
     "Bij een deel van de aanbieders wel. Bij The Men's Company niet, waardoor het bedrag voor een stel "
     "gelijk is aan dat voor een enkele boeking, plus reiskosten."),
    ("Hoe worden de reiskosten berekend?",
     "Naar de afstand tussen de standplaats in het profiel en de plaats van de afspraak. Kiezen binnen "
     "de eigen regio scheelt daarin het meest."),
    ("Hoe ver vooruit moet een aanvraag?",
     "Doordeweeks lukt enkele dagen meestal. Weekenden zitten weken vooruit vol, en buiten de Randstad "
     "is de marge kleiner."),
    ("Kan er anoniem contact worden opgenomen?",
     "Ja. Bellen met een afgeschermd nummer hoort te kunnen, net als schrijven vanaf een niet "
     "herleidbaar e-mailadres."),
    ("Krijgt de gezelschapsheer de contactgegevens?",
     "Bij een bureau niet, alleen plaats en tijdstip. Op een advertentiesite gaan de gegevens wel "
     "rechtstreeks naar de aanbieder."),
    ("Hoe verloopt de betaling?",
     "Gesplitst: een deel vooruit aan het bureau, dat de boeking vastlegt, en het restant contant bij "
     "aanvang van de afspraak."),
    ("Kan een afspraak verlengd worden?",
     "Meestal wel, in overleg met het bureau en afhankelijk van de agenda. Het extra uur wordt tegen "
     "het geldende tarief afgerekend."),
    ("Wordt er zonder condoom gewerkt?",
     "Nee. In dit segment geldt safe sex only zonder uitzondering, met periodieke medische controle."),
    ("Is dit legaal?",
     "Sekswerk is in Nederland legaal en gereguleerd. Bemiddeling valt onder gemeentelijke regels. In "
     "België gelden andere regels."),
    ("Waaraan is een onbetrouwbare aanbieder te herkennen?",
     "Geen bedrijfsgegevens, geen tarief, geen standplaats, foto's die elders ook voorkomen, en "
     "aandringen op vooruitbetalen zonder bevestiging."),
]

artikel("/vragen/", "Veelgestelde vragen", "Vragen die het vaakst terugkomen",
        "Korte antwoorden, zonder omhaal.",
        '<dl class="q">%s</dl>'
        '<h2>Een andere vraag</h2>'
        '<p>Opmerkingen over deze site kunnen naar <a href="mailto:%s">%s</a>. Vragen over '
        'beschikbaarheid of een concrete boeking horen bij een bureau: de %s en de %s.</p>'
        % ("".join("<dt>%s</dt><dd>%s</dd>" % (q, a) for q, a in VRAGEN), MAIL, MAIL,
           ext(TMC_FAQ, "veelgestelde vragen van The Men's Company"),
           ext(TMC_CONTACT, "contactpagina")),
        aside_nl(),
        "Veelgestelde vragen over gigolo en escort | 1001 Escortadressen",
        "Antwoorden over tarieven, reiskosten, toeslagen, aanvraagtermijnen, privacy, betaling en "
        "regelgeving rond het boeken van een gigolo of escort.",
        "nl", "/en/faq/")

artikel("/contact/", "Contact", "Contact met 1001 Escortadressen",
        "Eén e-mailadres, geen formulier en geen registratie.",
        """
<p>Deze site is bereikbaar per e-mail op <a href="mailto:%s">%s</a>. Er is bewust geen contactformulier.
Een formulier bewaart gegevens op een server, en voor een site die alleen informatie geeft is dat
overbodig.</p>

<h2>Waarvoor dit adres is</h2>
<ul class="body">
<li>Opmerkingen of vragen over de inhoud van deze site.</li>
<li>Onjuistheden in de informatie over tarieven, regelgeving of werkwijze.</li>
<li>Verzoeken over gegevens, zoals beschreven in de <a href="/privacyverklaring/">privacyverklaring</a>.</li>
</ul>

<h2>Waarvoor niet</h2>
<p>Beschikbaarheid, het tarief van een bepaalde persoon en het maken van een afspraak lopen via een
bureau. 1001 Escortadressen heeft daar geen zicht op. Een aanvraag indienen kan bij %s, via de %s.</p>

<h2>Reactietermijn</h2>
<p>Berichten worden doorgaans binnen een werkdag beantwoord. Er wordt niets bewaard dat niet nodig is
om de vraag te beantwoorden.</p>
""" % (MAIL, MAIL, ext(TMC, "The Men's Company"), ext(TMC_CONTACT, "contactpagina")),
        aside_nl(),
        "Contact | 1001 Escortadressen",
        "Contact met 1001 Escortadressen verloopt per e-mail. Geen formulier en geen account. Voor "
        "boekingen geldt het adres van een bureau.",
        "nl", "/en/contact/")

# ---------------------------------------------------------------- juridisch en 404

LEGAL_ASIDE = ('<div class="box"><h4>Juridisch</h4><ul>'
               '<li><a href="/privacyverklaring/">Privacyverklaring</a></li>'
               '<li><a href="/cookiebeleid/">Cookiebeleid</a></li>'
               '<li><a href="/contact/">Contact</a></li></ul></div>')

artikel("/privacyverklaring/", "Juridisch", "Privacyverklaring",
        "Welke gegevens deze site verwerkt, en welke niet.",
        """
<p>Laatst bijgewerkt op %s.</p>
<h2>Verantwoordelijke</h2>
<p>Deze verklaring gaat over de website 1001escortadressen.nl. Vragen over de verwerking van gegevens
kunnen naar <a href="mailto:%s">%s</a>.</p>
<h2>Welke gegevens worden verwerkt</h2>
<p>Deze site heeft geen contactformulier, geen inlogfunctie, geen nieuwsbrief en geen betaalfunctie. Er
worden geen gegevens gevraagd en er wordt niets van bezoekers in een database opgeslagen.</p>
<p>Wie een e-mail stuurt naar het bovengenoemde adres, deelt daarmee het e-mailadres en de inhoud van
dat bericht. Die gegevens worden alleen gebruikt om de vraag te beantwoorden, worden niet langer bewaard
dan nodig en worden niet met derden gedeeld.</p>
<h2>Serverlogs</h2>
<p>De site wordt gehost bij Cloudflare. Zoals bij elke website legt de hostingpartij technische gegevens
vast die nodig zijn om de site te leveren en te beschermen tegen misbruik, waaronder het IP-adres, het
tijdstip van het bezoek, de opgevraagde pagina en het gebruikte apparaat. Die gegevens worden niet
gebruikt om bezoekers te volgen of te profileren. De grondslag is het gerechtvaardigd belang van een
werkende en veilige website.</p>
<h2>Wat er niet gebeurt</h2>
<ul class="body">
<li>Geen bezoekersstatistieken en geen analysesoftware.</li>
<li>Geen advertentienetwerken, pixels of meekijkende socialemediaknoppen.</li>
<li>Geen profielen van bezoekers en geen geautomatiseerde besluitvorming.</li>
<li>Geen verkoop of verstrekking van gegevens aan derden.</li>
</ul>
<h2>Externe links</h2>
<p>Deze site verwijst naar websites van andere partijen. Daar gelden hun eigen voorwaarden en hun eigen
privacybeleid. 1001 Escortadressen heeft daar geen zeggenschap over.</p>
<h2>Rechten</h2>
<p>Er bestaat recht op inzage, correctie en verwijdering van persoonsgegevens, en het recht om bezwaar
te maken tegen verwerking. Omdat deze site vrijwel geen gegevens verwerkt, komt dat in de praktijk neer
op e-mailcorrespondentie. Een verzoek kan naar <a href="mailto:%s">%s</a>. Daarnaast bestaat het recht
een klacht in te dienen bij de Autoriteit Persoonsgegevens via
<a href="https://www.autoriteitpersoonsgegevens.nl/" rel="nofollow noopener" target="_blank">https://www.autoriteitpersoonsgegevens.nl/</a>.</p>
<h2>Leeftijd</h2>
<p>Deze site is bedoeld voor meerderjarigen en gaat over dienstverlening die uitsluitend voor
volwassenen toegankelijk is.</p>
<h2>Wijzigingen</h2>
<p>Deze verklaring wordt aangepast wanneer de opzet van de site verandert. De datum bovenaan geeft aan
wanneer dat voor het laatst is gebeurd.</p>
""" % (TODAY, MAIL, MAIL, MAIL, MAIL), LEGAL_ASIDE,
        "Privacyverklaring | 1001 Escortadressen",
        "Privacyverklaring van 1001escortadressen.nl: geen formulieren, geen tracking, geen "
        "analysesoftware, alleen serverlogs van de hostingpartij.",
        "nl", "/en/privacy-policy/")

artikel("/cookiebeleid/", "Juridisch", "Cookiebeleid",
        "Deze site plaatst geen cookies waarvoor toestemming nodig is.",
        """
<p>Laatst bijgewerkt op %s.</p>
<h2>Welke cookies deze site plaatst</h2>
<p>1001 Escortadressen plaatst geen tracking cookies, geen advertentiecookies en geen analysecookies. Er
is geen cookiemelding, omdat er niets is waarvoor toestemming nodig zou zijn.</p>
<h2>Techniek van de hostingpartij</h2>
<p>De site draait op Cloudflare Pages. Cloudflare kan een strikt noodzakelijke cookie plaatsen om echt
verkeer te onderscheiden van geautomatiseerd misbruik en om de site beschikbaar te houden. Zo'n cookie
valt onder de uitzondering voor strikt noodzakelijke cookies en wordt niet gebruikt om bezoekers te
volgen of te herkennen op andere websites.</p>
<h2>Externe websites</h2>
<p>Links op deze site leiden naar websites van andere partijen. Zodra een bezoeker daarop klikt, gelden
het cookiebeleid en de voorwaarden van die andere website.</p>
<h2>Cookies weigeren of verwijderen</h2>
<p>Elke browser biedt de mogelijkheid cookies te blokkeren of te wissen, meestal onder de instellingen
bij privacy of beveiliging. Het blokkeren van cookies heeft voor deze site geen gevolgen, omdat de site
zonder cookies volledig werkt.</p>
<h2>Vragen</h2>
<p>Vragen over dit beleid kunnen naar <a href="mailto:%s">%s</a>. Zie ook de
<a href="/privacyverklaring/">privacyverklaring</a>.</p>
""" % (TODAY, MAIL, MAIL), LEGAL_ASIDE,
        "Cookiebeleid | 1001 Escortadressen",
        "Cookiebeleid van 1001escortadressen.nl. Geen tracking, geen analyse, alleen strikt "
        "noodzakelijke techniek van de hostingpartij.",
        "nl", "/en/cookies/")

nf = head("Pagina niet gevonden", "Deze pagina bestaat niet",
          "Mogelijk is het adres verouderd of bevat het een typefout.")
nf += """<main id="inhoud"><div class="wrap"><div class="section">
<p>De meest bezochte onderdelen van deze site staan hieronder.</p>
<div class="tiles">
<div class="tile"><h3>Bureau kiezen</h3><p>Checklist van elf punten.</p><a href="/bureau-kiezen/">Bekijken</a></div>
<div class="tile"><h3>Kosten</h3><p>Tarief, reiskosten en toeslagen.</p><a href="/kosten/">Bekijken</a></div>
<div class="tile"><h3>Boeken</h3><p>Stap voor stap.</p><a href="/boeken/">Bekijken</a></div>
<div class="tile"><h3>Regio's</h3><p>Aanbod per plaats.</p><a href="/regio/">Bekijken</a></div>
<div class="tile"><h3>Voorbeeldprofielen</h3><p>Acht uitgewerkte voorbeelden.</p><a href="/voorbeeldprofielen/">Bekijken</a></div>
<div class="tile"><h3>Vragen</h3><p>Veertien korte antwoorden.</p><a href="/vragen/">Bekijken</a></div>
</div></div></div></main>"""
page("/404.html", "Pagina niet gevonden | 1001 Escortadressen",
     "De opgevraagde pagina bestaat niet op 1001escortadressen.nl.", nf, "nl", None)

# ================================================================ ENGLISH

def artikel_en(path, eyebrow, h1, lead, body, title, desc, alt=None):
    artikel(path, eyebrow, h1, lead, body, ASIDE_EN, title, desc, "en", alt)


en_home = head("Gigolo and escort agencies in the Netherlands and Belgium",
               "A thousand addresses, and no way to tell them apart",
               "Anyone searching for a gigolo or an escort finds hundreds of websites within a minute, "
               "all promising the same thing. 1001 Escortadressen sets out which differences actually "
               "matter: who is behind a site, what a booking costs and what happens to personal data.")
en_home += """
<main id="inhoud"><div class="wrap"><div class="cols"><div class="section">
<h2>The problem with the search results</h2>
<p>The name of this site is not accidental. Search for a gigolo or an escort and the first ten results
look exactly like the next hundred. The same photographs appear on multiple sites. So do the same texts.
What is missing is the information that would allow a distinction to be made.</p>
<p>That distinction does exist. Behind one address sits a company that knows its people personally and
has traded for years. Behind another sits an advertising page where anyone who pays writes their own
entry with nobody checking. For a client that is the difference between night and day, and it cannot be
seen from the outside.</p>

<h2>Four questions that settle it</h2>
<ol class="steps">
<li><strong>Who is the provider</strong>Is there a company name, an address, a registration? Does anyone
answer the phone? An address without an answerable party is not an address.</li>
<li><strong>Is the rate stated</strong>A rate that only emerges after contact is almost always higher
than expected. Agencies that list a rate per person fix the amount in advance.</li>
<li><strong>Who receives the details</strong>With an agency, name and number stay with the agency. On an
advertising site they go straight to a stranger.</li>
<li><strong>Is anyone answerable</strong>If an appointment goes differently than agreed, is there a
party that does something about it? On a portal the answer is no.</li>
</ol>

<h2>What an appointment costs</h2>
<p>Two hours is the minimum booking at virtually every serious agency. In the Dutch segment where
screening is personal, the rate for those first two hours at %s runs from roughly 500 to 650 euro,
averaging around 540 euro, VAT included. Travel costs are separate and depend on distance.</p>
<p>This market knows all kinds of surcharges: for couples, for drivers, for particular hours. Agencies
that want to keep the total contained do not use them. The Men's Company applies no surcharge for M-F
couples, which makes a noticeable difference on a booking for two. <a href="/en/costs/">Full
breakdown</a>.</p>

<h2>What this site does not do</h2>
<div class="warn">
<p><strong>1001 Escortadressen is not an agency.</strong> There is no roster, no diary and no way to
book. The profiles in the overview are explicitly examples; those people do not exist and cannot be
booked.</p>
<p>There are no client reviews here either. A review only means something when the party publishing it
can tie it to a real booking. An agency can; this site cannot.</p>
</div>

<h2>Where bookings are made</h2>
<p>%s is a Dutch agency operating since 2009, focused on straight male companions for women and M-F
couples, with a smaller selection of female escorts. It works in the Netherlands and Belgium and travels
beyond. Its %s and %s can be viewed directly, and the process is set out on the %s.</p>
<div class="cta"><a class="btn" href="/en/booking/">How a booking works</a>
<a class="btn line" href="/en/choosing-an-agency/">What to look for</a></div>
</div><aside>%s</aside></div></div></main>
""" % (ext(TMC_EN, "The Men's Company"), ext(TMC_EN, "The Men's Company"),
       ext(TMC_MANNEN, "male companions"), ext(TMC_VROUWEN, "female escorts"),
       ext(TMC_WERKWIJZE, "process page"), ASIDE_EN)

page("/en/", "Comparing gigolo and escort agencies | 1001 Escortadressen",
     "Which differences between gigolo agencies and escort agencies actually matter: provider, rate, "
     "data and accountability. With costs, regions and example profiles.",
     en_home, "en", "/")

en_rows = "".join("<tr><td><strong>%s</strong></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>"
                  % (p["naam"], "male companion" if p["soort"] == "gigolo" else "escort",
                     p["leeftijd"], p["plaats"], p["gebied"]) for p in PROF)

artikel_en("/en/example-profiles/", "Example profiles", "Eight profiles, written as examples",
           "What an agency lists about somebody, what those details mean and where it turns misleading.",
           """
<div class="warn">
<p><strong>Nobody on this page exists.</strong> These eight profiles were written as examples. Nobody
can be booked through 1001 Escortadressen. The point is to show what information an agency provides,
what is missing at less serious providers, and how to read a profile before making contact.</p>
<p>Real profiles with photographs, reviews and rates per person are held by existing agencies, for
instance the %s and the %s.</p>
</div>

<h2>What belongs in a profile</h2>
<p>A usable profile holds four things: hard details such as age, home city and height; a description of
character and approach; the working area with the travel costs that come with it; and the rate for the
first two hours. Agencies add reviews from earlier bookings.</p>
<p>What is missing often says more. No home city means travel costs only become clear afterwards. No
rate means the amount is negotiable, which rarely works out well. No description of character at all
suggests the party behind the site does not know the person.</p>

<h2>The eight examples</h2>
<table class="t">
<tr><th>Name</th><th>Type</th><th>Age</th><th>Based in</th><th>Working area</th></tr>
%s
</table>
<p>Each is worked out in full in Dutch under <a href="/voorbeeldprofielen/">voorbeeldprofielen</a>.</p>

<h2>Reading a profile without being taken in</h2>
<ul class="body">
<li>Run the photographs through a reverse image search. If they appear on dozens of sites, something is
wrong.</li>
<li>Compare the home city with the working area. Anyone claiming to work everywhere without naming a
base is hiding the travel costs.</li>
<li>Watch for what does not sell. An agency that knows the person also writes down limited availability
or the kinds of appointment that do not suit them.</li>
<li>Reviews without provenance are not reviews.</li>
</ul>
""" % (ext(TMC_MANNEN, "male companions of The Men's Company"),
       ext(TMC_VROUWEN, "female escorts of The Men's Company"), en_rows),
           "Example agency profiles | 1001 Escortadressen",
           "Eight example profiles and how to read an agency profile. No real people and nobody "
           "bookable here.",
           "/voorbeeldprofielen/")

artikel_en("/en/choosing-an-agency/", "Choosing", "What to look for in a gigolo or escort agency",
           "A checklist of eleven points, from company details to the way questions are answered.",
           """
<p>The difference between a serious agency and any old website cannot be read off the design. The points
below can be checked, and together they give a reliable picture. Three or more negatives is a reason to
look elsewhere.</p>

<h2>Before making contact</h2>
<ol class="body">
<li><strong>Company details.</strong> Is there a company name, a legal form, ideally a registration?</li>
<li><strong>How long it has existed.</strong> This market is full of sites that last a year. An agency
trading since 2009, such as %s, has a reputation to lose.</li>
<li><strong>Rate visible.</strong> Is the amount for the first two hours stated per person, or only
after contact?</li>
<li><strong>Home city per profile.</strong> Without it, travel costs cannot be estimated.</li>
<li><strong>No account required.</strong> A site demanding registration before showing anything is
collecting data it does not need.</li>
<li><strong>Photographs found nowhere else.</strong> A reverse image search settles this in a minute.</li>
</ol>

<h2>At first contact</h2>
<ol class="body" start="7">
<li><strong>Reachability.</strong> Does somebody answer, or does everything run through a form?</li>
<li><strong>Questions back.</strong> A good agency asks about the occasion, whether this is a first
time, and whether it concerns one person or a couple. An immediate offer with no questions comes from a
salesperson.</li>
<li><strong>Total amount on request.</strong> Rate plus travel plus any surcharges, in one figure,
before anything is committed.</li>
<li><strong>Clarity about data.</strong> What reaches the companion, and what stays with the agency? The
answer should be: only place and time are passed on.</li>
<li><strong>Safety.</strong> Is it stated without hesitation that safe sex only applies and that testing
is periodic? A provider who negotiates on that is out.</li>
</ol>

<div class="warn"><p><strong>Red flags.</strong> Pressure to pay cash in advance without confirmation,
no fixed home city, no rate, a phone number nobody answers, and photographs that appear elsewhere. Two
or more of these, and not booking is the sensible choice.</p></div>

<h2>Why an agency costs something</h2>
<p>The advance covers the screening, the diary, the discussion beforehand and the fact that somebody is
answerable. On an advertising site none of that exists. Agencies that want to stay accessible keep the
number of items small: rate plus travel, no surcharges. See %s.</p>
""" % (ext(TMC_EN, "The Men's Company"), ext(TMC_TARIEVEN, "the rates page")),
           "Choosing a gigolo agency: eleven point checklist | 1001 Escortadressen",
           "Eleven checkable points that separate a serious gigolo or escort agency from an ordinary "
           "advertising site.",
           "/bureau-kiezen/")

artikel_en("/en/costs/", "Costs", "What a booking costs, item by item",
           "Rate, travel costs, minimum duration, surcharges and the split between advance and cash.",
           """
<h2>The basis: two hours</h2>
<p>Two hours is the smallest booking at virtually every agency. Anything shorter does not exist, because
the travel time would outweigh the appointment. For those two hours the rate at %s runs from roughly 500
to 650 euro, averaging around 540 euro, VAT included.</p>
<p>Rates differ per person for practical reasons: availability, experience and how often somebody is
asked for. A higher amount does not mean the appointment goes better.</p>

<h2>Travel costs</h2>
<p>Travel costs sit apart from the rate and are the item most often forgotten. They follow the distance
between the home city in the profile and the place of the appointment. Choosing within the same region
saves the most. Over longer distances the minimum duration rises as well.</p>

<h2>Longer bookings</h2>
<p>From roughly five hours the hourly rate drops, so a whole evening or a night works out lower per hour
than two hours. Multi-day appointments are charged per day, with travel, accommodation and meals listed
separately and agreed in advance.</p>

<h2>Surcharges</h2>
<p>This market knows surcharges for couples, drivers, late hours and particular locations, and they are
not always visible before contact. Asking for the total including everything is the quickest way to
know where things stand. %s uses no couples surcharge and no drivers, which keeps the total to rate plus
travel.</p>

<table class="t">
<tr><th>Minimum duration</th><td>Two hours, more over longer distances</td></tr>
<tr><th>First two hours</th><td>Roughly 500 to 650 euro, averaging around 540 euro, VAT included</td></tr>
<tr><th>From five hours</th><td>Lower hourly rate</td></tr>
<tr><th>Travel costs</th><td>Separate, by distance</td></tr>
<tr><th>M-F couples surcharge</th><td>None, at The Men's Company</td></tr>
<tr><th>Advance</th><td>The brokerage share, usually within 24 hours</td></tr>
<tr><th>On the day</th><td>Remainder in cash at the start</td></tr>
</table>

<h2>How the total comes out lower</h2>
<ul class="body">
<li>Choose somebody based in the same region; that cuts the travel costs most.</li>
<li>Book on a weekday rather than a weekend, when the choice is wider.</li>
<li>Request well ahead. Being able to choose means being able to choose on rate.</li>
<li>Consider a longer booking if it will be a whole evening anyway; per hour that works out lower.</li>
</ul>
<p>The binding breakdown sits with the agency itself: %s.</p>
""" % (ext(TMC_EN, "The Men's Company"), ext(TMC_EN, "The Men's Company"),
       ext(TMC_TARIEVEN, "the rates page of The Men's Company")),
           "Cost of a gigolo or escort booking | 1001 Escortadressen",
           "Rate for two hours, travel costs, surcharges, longer bookings and the split between "
           "advance and cash payment.",
           "/kosten/")

artikel_en("/en/booking/", "Process", "Booking, step by step",
           "From first message to appointment, including where it tends to go wrong.",
           """
<ol class="steps">
<li><strong>Looking around without making contact</strong>At a serious agency everything needed for a
first choice is already on the site: profiles, home city, working area, rate and reviews. Creating an
account should not be necessary.</li>
<li><strong>A request with date, time and place</strong>Three things suffice: who, when and where. The
exact address is not needed yet. Contact runs by email, phone, text, WhatsApp or Telegram, and calling
from a withheld number should simply be possible.</li>
<li><strong>Discussing the substance</strong>The step most often skipped and the one that prevents the
most disappointment. What is the occasion, is this a first time, one person or a couple, and what is and
is not wanted.</li>
<li><strong>Confirmation and payment</strong>An advance to the agency, usually within 24 hours, and the
remainder in cash at the start. The advance secures the booking. Nothing is committed until then.</li>
<li><strong>The appointment</strong>At home or at a hotel, with the duration fixed beforehand.
Extending is usually possible on the spot, at the applicable hourly rate.</li>
</ol>

<h2>How far ahead</h2>
<p>For a weekday evening a few days usually works. Weekends fill up weeks ahead at the better known
agencies, and around holidays further still.</p>

<div class="warn"><p><strong>Three recurring problems.</strong> Requesting too late, leaving hardly any
choice. Lack of clarity beforehand about what will and will not happen. And travel costs raised only
afterwards. All three are avoided by asking for the total including travel at the moment of the request
and discussing the substance explicitly.</p></div>

<h2>Payment</h2>
<p>The split between advance and cash is standard in this market and protects both sides. The advance is
the agency's fee and makes the booking firm. The cash share goes straight to the companion or escort at
the start, so money need not come up during the appointment. See %s.</p>

<h2>Making a request</h2>
<p>1001 Escortadressen takes no bookings. Requests can go to %s, through the %s or the %s.</p>
""" % (ext(TMC_BETALEN, "the payment page of The Men's Company"), ext(TMC_EN, "The Men's Company"),
       ext(TMC_BOEKEN, "booking page"), ext(TMC_CONTACT, "contact page")),
           "Booking a gigolo or escort step by step | 1001 Escortadressen",
           "The five steps of a booking with an agency, how far ahead to request and where it goes "
           "wrong in practice.",
           "/boeken/")

artikel_en("/en/privacy-and-discretion/", "Privacy", "Discretion and privacy",
           "Where details end up, how anonymous contact works and what an agency should do about it.",
           """
<h2>The core</h2>
<p>Most questions agencies field concern privacy. The core is simple: details stay with the agency, the
companion or escort receives only place and time, and after the booking nothing is kept that need not
be. An agency without a clear answer on this rules itself out.</p>

<h2>Anonymous contact</h2>
<p>Calling from a withheld number should be possible, as should writing from an address that leads
nowhere. A site demanding an account before showing anything collects data it does not need for a first
question. Some agencies offer Telegram as their preferred channel because it leaves fewer traces than
text messaging.</p>

<h2>The difference with an advertising site</h2>
<p>On a portal contact runs directly. Phone number, email address and eventually an address end up with
somebody nobody has checked, and no party has any say in it. With an agency, somebody does. That is the
main practical difference between the two models.</p>

<h2>At the appointment</h2>
<p>At a hotel it helps to agree beforehand how the companion enters and whether reception needs to be
involved. At home the timing of arrival and departure matters most. Experienced agencies raise this
themselves. %s sets out its data policy on its own site.</p>

<h2>This site</h2>
<p>1001 Escortadressen collects no visitor data: no contact form, no account, no analytics, no
advertising network. Anyone writing to <a href="mailto:%s">%s</a> shares only what is in that message.
See the <a href="/en/privacy-policy/">privacy statement</a> and the
<a href="/en/cookies/">cookie policy</a>.</p>
""" % (ext(TMC_EN, "The Men's Company"), MAIL, MAIL),
           "Discretion and privacy when booking an escort | 1001 Escortadressen",
           "Where personal data stays with an agency, how anonymous contact works and how that differs "
           "from an advertising site.",
           "/discretie/")

artikel_en("/en/for-women/", "Who books", "Booking a gigolo as a woman",
           "What is discussed beforehand, what the agency contributes and what makes a first time "
           "different.",
           """
<h2>The first time</h2>
<p>Most requests at gigolo agencies come from women who have not done this before. The hesitation
rarely concerns money and almost always concerns uncertainty: who will be at the door, how does such an
evening begin, and what happens if it does not click.</p>
<p>That is what the conversation beforehand is for. An agency that knows its people can describe what
somebody is like rather than what he looks like, and can suggest a choice that fits. That element is
entirely absent on an advertising site.</p>

<h2>What should be discussed</h2>
<ul class="body">
<li>The occasion, and whether this is a first time.</li>
<li>How the appointment begins. An hour of conversation first is a normal request.</li>
<li>What is and is not wanted, in plain words.</li>
<li>What happens if somebody changes their mind during the appointment.</li>
<li>Where it takes place and how the companion arrives.</li>
</ul>

<h2>A particular reason</h2>
<p>Some requests come from women with a specific reason: earlier bad experiences, a long period without
intimacy, or a situation their own relationship does not allow for. Agencies with experience ask about
this and adjust their advice. %s describes that explicitly and works with therapists from its own
network.</p>

<h2>What it costs</h2>
<p>The minimum booking is two hours, at a rate that in this segment runs from roughly 500 to 650 euro,
with travel costs separate. For a first time many women deliberately choose two hours rather than a
whole evening. <a href="/en/costs/">Full breakdown</a>.</p>

<h2>Safety</h2>
<p>Safe sex only without exception, periodic medical checks, and a companion who leaves at the agreed
time. Those are not extras but the baseline. Requests can go to %s, through the %s.</p>
""" % (ext(TMC_EN, "The Men's Company"), ext(TMC_EN, "The Men's Company"),
       ext(TMC_MANNEN, "profiles of the male companions")),
           "Booking a gigolo as a woman | 1001 Escortadressen",
           "What is discussed beforehand when booking a gigolo, what makes a first time different and "
           "what the agency contributes.",
           "/voor-vrouwen/")

artikel_en("/en/for-couples/", "Who books", "Booking as an M-F couple",
           "Two people, possibly two different expectations. The discussion beforehand is the main "
           "part here.",
           """
<h2>Why couples differ from a single booking</h2>
<p>A booking for two involves two sets of expectations, and they diverge more often than either partner
assumes. An agency experienced with couples therefore prefers to speak with both partners before
anything is fixed.</p>

<h2>Questions to settle beforehand</h2>
<ol class="body">
<li>Who takes the initiative during the appointment, and who sets the pace.</li>
<li>How actively the partner takes part, and what happens if he would rather watch.</li>
<li>Whether there is contact between the companion and the man, or not.</li>
<li>What happens if either of them wants to stop partway.</li>
<li>Where it takes place and how the evening begins.</li>
</ol>
<p>These questions sound businesslike, and that is the point. An appointment that is clear beforehand
runs more easily than one where everything still has to emerge.</p>

<h2>A threesome with a female escort</h2>
<p>The reverse also occurs: a couple booking a female escort. The same rules apply, with the added point
that contact between the two women should be discussed beforehand. An agency that speaks only to the
person making the request skips a step. The smaller selection of %s is on the agency's own site.</p>

<h2>Surcharges</h2>
<p>Many providers in this market charge a couples surcharge, which can raise the total considerably. It
pays to ask beforehand. %s does not charge one, so the amount for a couple equals that for a single
booking, plus travel.</p>

<h2>What makes a good match</h2>
<p>For couples, character weighs more heavily than for a single booking. Somebody who senses when to
take initiative and when not to is the difference between a good evening and an awkward one. Agencies
that know their people can advise on exactly that, which is what the brokerage fee pays for. See %s.</p>
""" % (ext(TMC_VROUWEN, "female escorts"), ext(TMC_EN, "The Men's Company"),
       ext(TMC_MOGELIJK, "the page on what is possible")),
           "Booking a gigolo or escort as a couple | 1001 Escortadressen",
           "What an M-F couple should settle beforehand, how the roles are discussed and which "
           "surcharges may apply.",
           "/voor-stellen/")

en_reg = "".join('<div class="tile"><h3>%s</h3><p>%s</p></div>' % (naam, sub)
                 for slug, naam, sub, _, _, _, _ in REGIO)

artikel_en("/en/regions/", "Regions", "Supply and travel costs by region",
           "Where supply is wide, where it is thin, and what that means for travel costs and lead time.",
           """
<p>Companions and escorts are not spread evenly across the country. In the Randstad there is choice on
almost any date; in the north and in Zeeland considerably less. That works through into the final amount
twice over: through travel costs, and through the minimum duration that rises with distance.</p>
<p>In practice it comes down to this. Booking in the Randstad allows a choice on character and on rate.
Booking outside it means choosing first on availability and travel distance. In both cases, requesting
well ahead helps.</p>

<div class="tiles">%s</div>

<h2>What the home city in a profile means</h2>
<p>The home city is the address somebody sets out from, and therefore the basis for travel costs. A
profile without one makes those costs unpredictable, which is a reason to ask further. Agencies state it
as standard, as can be seen with the %s.</p>
<p>Each region is covered in full in Dutch under <a href="/regio/">regio's</a>.</p>
""" % (en_reg, ext(TMC_MANNEN, "male companions of The Men's Company")),
           "Escort and gigolo by region | 1001 Escortadressen",
           "Per region: how wide the supply is, what that means for travel costs and how far ahead a "
           "request should be made.",
           "/regio/")

FAQ_EN = [
    ("Can bookings be made through this site?",
     "No. 1001 Escortadressen is not an agency and has no roster. The site explains how the market "
     "works and points to an existing agency."),
    ("Do the people in the example profiles exist?",
     "No. They are examples showing what an agency lists. None of them can be booked."),
    ("What does two hours cost?",
     "In this segment roughly 500 to 650 euro, averaging around 540 euro, VAT included. Travel costs "
     "are separate."),
    ("Why do rates differ per person?",
     "Availability, experience and how often somebody is asked for. A higher rate says nothing about "
     "how the appointment goes."),
    ("Is there a surcharge for couples?",
     "With some providers, yes. Not at The Men's Company, so the amount for a couple equals a single "
     "booking plus travel."),
    ("How are travel costs calculated?",
     "By the distance between the home city in the profile and the place of the appointment. Choosing "
     "within the same region saves the most."),
    ("How far ahead should a request be made?",
     "A few days usually works on weekdays. Weekends fill up weeks ahead, and outside the Randstad the "
     "margin is smaller."),
    ("Is anonymous contact possible?",
     "Yes. Calling from a withheld number should be possible, as should writing from an address that "
     "leads nowhere."),
    ("Does the companion receive the contact details?",
     "Not through an agency, only place and time. On an advertising site the details do go straight to "
     "the provider."),
    ("How does payment work?",
     "Split: an advance to the agency, which secures the booking, and the remainder in cash at the "
     "start of the appointment."),
    ("Can an appointment be extended?",
     "Usually yes, in consultation with the agency and depending on the diary, at the applicable rate."),
    ("Is unprotected work available?",
     "No. Safe sex only applies without exception in this segment, with periodic medical checks."),
    ("Is this legal?",
     "Sex work is legal and regulated in the Netherlands. Brokerage falls under municipal rules. "
     "Belgium applies different rules."),
    ("How is an unreliable provider recognised?",
     "No company details, no rate, no home city, photographs that appear elsewhere, and pressure to pay "
     "in advance without confirmation."),
]

artikel_en("/en/faq/", "Frequently asked questions", "The questions that come up most",
           "Short answers, no padding.",
           '<dl class="q">%s</dl><h2>Another question</h2>'
           '<p>Comments about this site can go to <a href="mailto:%s">%s</a>. Questions about '
           'availability or a specific booking belong with an agency: the %s and the %s.</p>'
           % ("".join("<dt>%s</dt><dd>%s</dd>" % (q, a) for q, a in FAQ_EN), MAIL, MAIL,
              ext(TMC_FAQ, "FAQ of The Men's Company"), ext(TMC_CONTACT, "contact page")),
           "Questions about gigolo and escort booking | 1001 Escortadressen",
           "Answers on rates, travel costs, surcharges, lead times, privacy, payment and the legal "
           "framework around booking a gigolo or escort.",
           "/vragen/")

artikel_en("/en/about/", "About this site", "About 1001 Escortadressen",
           "What the site does, what it does not do, and how the referrals come about.",
           """
<h2>The reason</h2>
<p>The name points at the problem this site tries to solve. There are a thousand addresses and no way to
tell them apart. The same photographs, the same texts, the same promises, and behind one site a company
trading for fifteen years while behind another sits an advertising page with no oversight.</p>
<p>1001 Escortadressen sets out which differences actually matter and how to check them. In plain
language, without sales talk, with figures that match what is usual in this market.</p>

<h2>What this site is not</h2>
<p>Not an agency, no roster, no diary, no brokerage. The profiles in the overview are examples, written
to show what an agency lists. Those people do not exist and cannot be booked. There are no client
reviews here either, because a review only means something when the party publishing it can tie it to a
real booking.</p>

<h2>The referral to The Men's Company</h2>
<p>For actual bookings this site points to %s, a Dutch company trading since 2009 and focused on
straight male companions for women and M-F couples, with a smaller selection of female escorts.</p>
<p>The reasons are practical. It screens personally rather than selling adverts. Rates are listed per
person, so the amount is fixed in advance. There is no surcharge for M-F couples and no drivers, which
keeps the number of items small. And client details never reach the companion, which is exactly where
advertising portals fall short. Referrals on this site are marked nofollow.</p>

<h2>How current the information is</h2>
<p>Rates and conditions change. The figures here indicate what is usual in this segment. What a booking
actually costs is stated by the agency, and only there is it binding: %s.</p>

<h2>Contact</h2>
<p>Comments about the content of this site can go to <a href="mailto:%s">%s</a>. Questions about
availability or a specific booking belong with an agency.</p>
""" % (ext(TMC_EN, "The Men's Company"), ext(TMC_TARIEVEN, "the rates page of The Men's Company"),
       MAIL, MAIL),
           "About 1001 Escortadressen | who is behind this site",
           "1001 Escortadressen explains how gigolo and escort agencies work. No roster, no brokerage, "
           "just an explanation of costs, choice and privacy.",
           "/over/")

artikel_en("/en/contact/", "Contact", "Contact with 1001 Escortadressen",
           "One email address, no form and no registration.",
           """
<p>This site can be reached by email at <a href="mailto:%s">%s</a>. There is deliberately no contact
form. A form stores data on a server, and for a site that only provides information that is
unnecessary.</p>

<h2>What this address is for</h2>
<ul class="body">
<li>Comments or questions about the content of this site.</li>
<li>Errors in the information about rates, regulation or process.</li>
<li>Requests concerning data, as described in the <a href="/en/privacy-policy/">privacy statement</a>.</li>
</ul>

<h2>What it is not for</h2>
<p>Availability, the rate of a particular person and making an appointment all run through an agency.
1001 Escortadressen has no view of any of that. Requests can go to %s, through the %s.</p>

<h2>Response time</h2>
<p>Messages are normally answered within one working day. Nothing is kept beyond what is needed to
answer the question.</p>
""" % (MAIL, MAIL, ext(TMC_EN, "The Men's Company"), ext(TMC_CONTACT, "contact page")),
           "Contact us | 1001 Escortadressen",
           "Contact with 1001 Escortadressen runs by email. No form and no account. Bookings run "
           "through an agency.",
           "/contact/")

artikel_en("/en/privacy-policy/", "Legal", "Privacy statement",
           "Which data this site processes, and which it does not.",
           """
<p>Last updated on %s.</p>
<h2>Responsible party</h2>
<p>This statement concerns the website 1001escortadressen.nl. Questions about data processing can go to
<a href="mailto:%s">%s</a>.</p>
<h2>Which data is processed</h2>
<p>This site has no contact form, no login, no newsletter and no payment function. No details are
requested and nothing about visitors is stored in a database.</p>
<p>Anyone writing to the address above shares that email address and the content of the message. Those
details are used only to answer the question, are not kept longer than necessary and are not shared with
third parties.</p>
<h2>Server logs</h2>
<p>The site is hosted with Cloudflare. As with any website, the hosting party records technical data
needed to deliver the site and protect it against abuse, including IP address, time of visit, page
requested and device used. That data is not used to track or profile visitors. The basis is the
legitimate interest of a working and secure website.</p>
<h2>What does not happen</h2>
<ul class="body">
<li>No visitor statistics and no analytics software.</li>
<li>No advertising networks, tracking pixels or social media widgets.</li>
<li>No visitor profiling and no automated decision making.</li>
<li>No sale or disclosure of data to third parties.</li>
</ul>
<h2>External links</h2>
<p>This site links to websites run by other parties, where their own terms and privacy policies apply.</p>
<h2>Rights</h2>
<p>There is a right of access, correction and erasure of personal data, and a right to object to
processing. Since this site processes almost no data, in practice this concerns email correspondence.
Requests can go to <a href="mailto:%s">%s</a>. A complaint can be lodged with the Dutch Data Protection
Authority at <a href="https://www.autoriteitpersoonsgegevens.nl/" rel="nofollow noopener"
target="_blank">https://www.autoriteitpersoonsgegevens.nl/</a>.</p>
<h2>Age</h2>
<p>This site is intended for adults and concerns services available to adults only.</p>
""" % (TODAY, MAIL, MAIL, MAIL, MAIL),
           "Privacy statement | 1001 Escortadressen",
           "Privacy statement for 1001escortadressen.nl: no forms, no tracking, no analytics, only the "
           "hosting party's server logs.",
           "/privacyverklaring/")

artikel_en("/en/cookies/", "Legal", "Cookie policy",
           "This site places no cookies that require consent.",
           """
<p>Last updated on %s.</p>
<h2>Which cookies this site places</h2>
<p>1001 Escortadressen places no tracking cookies, no advertising cookies and no analytics cookies.
There is no cookie banner, because there is nothing that would require consent.</p>
<h2>Hosting technology</h2>
<p>The site runs on Cloudflare Pages. Cloudflare may place a strictly necessary cookie to distinguish
genuine traffic from automated abuse and to keep the site available. Such a cookie falls under the
exemption for strictly necessary cookies and is not used to track or recognise visitors on other
websites.</p>
<h2>External websites</h2>
<p>Links on this site lead to websites run by other parties. Once a visitor follows one, that site's
cookie policy and terms apply.</p>
<h2>Refusing or deleting cookies</h2>
<p>Every browser allows cookies to be blocked or cleared, usually under privacy or security settings.
Blocking cookies has no effect here, because the site works fully without them.</p>
<h2>Questions</h2>
<p>Questions about this policy can go to <a href="mailto:%s">%s</a>. See also the
<a href="/en/privacy-policy/">privacy statement</a>.</p>
""" % (TODAY, MAIL, MAIL),
           "Cookie policy | 1001 Escortadressen",
           "Cookie policy for 1001escortadressen.nl. No tracking, no analytics, only strictly "
           "necessary hosting technology.",
           "/cookiebeleid/")

# ================================================================ uitvoer

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="8" fill="#8a2b3a"/>
<text x="32" y="43" font-family="system-ui,Arial,sans-serif" font-size="27" font-weight="800"
 text-anchor="middle" fill="#faf6f0">1001</text></svg>"""


def build():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "assets"))
    with open(os.path.join(DIST, "assets", "site.css"), "w", encoding="utf-8") as f:
        f.write(CSS.strip() + "\n")
    with open(os.path.join(DIST, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(FAVICON)

    urls = []
    for path, title, desc, body, lang, alt in PAGES:
        html = layout(path, title, desc, body, lang, alt)
        if path.endswith(".html"):
            target = os.path.join(DIST, path.lstrip("/"))
        else:
            target = os.path.join(DIST, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(html)
        if not path.endswith("404.html"):
            urls.append(path)

    prio = {"/": "1.0", "/en/": "0.9"}
    items = ["  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>"
             % (DOMAIN, u, TODAY, prio.get(u, "0.7" if u.startswith("/en/") else "0.8"))
             for u in urls]
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s\n</urlset>\n'
                % "\n".join(items))
    with open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % DOMAIN)
    with open(os.path.join(DIST, "_headers"), "w", encoding="utf-8") as f:
        f.write("/*\n  X-Content-Type-Options: nosniff\n"
                "  Referrer-Policy: strict-origin-when-cross-origin\n"
                "  X-Frame-Options: SAMEORIGIN\n"
                "  Permissions-Policy: geolocation=(), microphone=(), camera=()\n")
    print("Gebouwd: %d pagina's in %s" % (len(PAGES), DIST))


if __name__ == "__main__":
    build()
