#!/usr/bin/env python3
"""Controle op een gebouwde dist-map. Gebruik: python3 check.py <dist-map>"""

import os
import re
import sys
from collections import defaultdict

DIST = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "dist")
problems = []

TWEEDE_PERSOON = re.compile(
    r"(?<![\w-])(je|jij|jou|jouw|jullie|u|uw|we|wij|ons|onze|jezelf|uzelf)(?![\w-])", re.I)
DUMMY = re.compile(r"(lorem ipsum|todo|tbd|placeholder|xxx+|nog in te vullen|voorbeeldtekst"
                   r"|vul hier|opmerking voor|noot voor de klant)", re.I)
DASH = re.compile(r"[—]|\s–\s")
TAGS = re.compile(r"<[^>]+>")
SCRIPTSTYLE = re.compile(r"<(script|style)[^>]*>.*?</\1>", re.S | re.I)

files = []
for base, _, names in os.walk(DIST):
    for n in names:
        if n.endswith(".html"):
            files.append(os.path.join(base, n))

def url_of(fp):
    rel = os.path.relpath(fp, DIST).replace(os.sep, "/")
    if rel.endswith("/index.html"):
        return "/" + rel[:-len("index.html")]
    if rel == "index.html":
        return "/"
    return "/" + rel

known = set()
for fp in files:
    known.add(url_of(fp))
for base, _, names in os.walk(DIST):
    for n in names:
        rel = os.path.relpath(os.path.join(base, n), DIST).replace(os.sep, "/")
        known.add("/" + rel)

titles = defaultdict(list)
descs = defaultdict(list)

for fp in files:
    url = url_of(fp)
    raw = open(fp, encoding="utf-8").read()
    lang = "nl"
    m = re.search(r'<html lang="([a-z]{2})"', raw)
    if m:
        lang = m.group(1)

    t = re.search(r"<title>(.*?)</title>", raw, re.S)
    d = re.search(r'<meta name="description" content="(.*?)"', raw, re.S)
    if not t or not t.group(1).strip():
        problems.append("%s: geen title" % url)
    else:
        titles[t.group(1).strip()].append(url)
        if len(t.group(1).strip()) > 75:
            problems.append("%s: title langer dan 75 tekens (%d)" % (url, len(t.group(1).strip())))
    if not d or not d.group(1).strip():
        problems.append("%s: geen meta description" % url)
    else:
        descs[d.group(1).strip()].append(url)
        L = len(d.group(1).strip())
        if L > 170:
            problems.append("%s: description langer dan 170 tekens (%d)" % (url, L))
    if '<link rel="canonical"' not in raw:
        problems.append("%s: geen canonical" % url)
    if "<h1" not in raw:
        problems.append("%s: geen h1" % url)

    # interne links
    for href in re.findall(r'href="(/[^"#]*)(?:#[^"]*)?"', raw):
        if href.startswith("//"):
            continue
        if href not in known:
            problems.append("%s: kapotte interne link naar %s" % (url, href))

    # externe links moeten nofollow hebben
    for tag in re.findall(r"<a\b[^>]*>", raw):
        if 'href="http' in tag and "nofollow" not in tag:
            problems.append("%s: externe link zonder nofollow: %s" % (url, tag[:110]))
        if 'target="_blank"' in tag and "noopener" not in tag:
            problems.append("%s: target=_blank zonder noopener: %s" % (url, tag[:110]))

    body = SCRIPTSTYLE.sub(" ", raw)
    text = TAGS.sub(" ", body)
    text = re.sub(r"&[a-z]+;", " ", text)
    text = re.sub(r"\s+", " ", text)

    if DUMMY.search(text):
        problems.append("%s: dummytekst gevonden: %s" % (url, DUMMY.search(text).group(0)))
    if DASH.search(raw):
        problems.append("%s: em-dash of los liggend streepje gevonden" % url)
    if lang == "nl":
        m = TWEEDE_PERSOON.search(text)
        if m:
            i = m.start()
            problems.append("%s: aanspreekvorm '%s' in: ...%s..."
                            % (url, m.group(0), text[max(0, i - 60):i + 60].strip()))
    if re.search(r"%[sd]\b", text):
        problems.append("%s: niet ingevulde opmaakplaceholder" % url)

for t, urls in titles.items():
    if len(urls) > 1:
        problems.append("dubbele title op %s" % ", ".join(urls))
for d, urls in descs.items():
    if len(urls) > 1:
        problems.append("dubbele description op %s" % ", ".join(urls))

for extra in ("sitemap.xml", "robots.txt", "404.html", "favicon.svg"):
    if not os.path.exists(os.path.join(DIST, extra)):
        problems.append("ontbrekend bestand: %s" % extra)

print("%d HTML-pagina's gecontroleerd in %s" % (len(files), DIST))
if problems:
    print("\n%d punten:" % len(problems))
    for p in problems:
        print("  - " + p)
    sys.exit(1)
print("Geen problemen gevonden.")
