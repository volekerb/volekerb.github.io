"""Render the factory series as static HTML and Markdown."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "factory"
NOTES = json.loads((ROOT / "content" / "factory-notes.json").read_text())
SERIES = "Building an AI factory"
INTRO = "What I learned running Hivemill at home, from the first crowded queue to the checks that decide whether a change can ship."


def page(title, description, body, data, alternate=""):
    markup = json.dumps({"@context": "https://schema.org", **data}, ensure_ascii=False, indent=2).replace("<", r"\u003c")
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} · Seva Brekelov</title><meta name="description" content="{escape(description)}">
<link rel="stylesheet" href="../portfolio-3.css?v=92ce920b27">{alternate}
<script type="application/ld+json">{markup}</script></head><body>
<a href="#story" class="skip">Skip to article</a><div class="wrap"><header>
<a href="../" class="name"><span class="monogram" aria-hidden="true">sb.</span> Seva Brekelov</a>
<nav aria-label="Main"><a href="../#projects">Projects</a><a href="../#skills">Toolkit</a><a href="../#writing">Writing</a><a href="../#readings">Readings</a></nav>
</header><main id="story" class="longform series-page">{body}</main>
<footer><a href="../#writing">All writing</a><div><a href="../about.txt">Profile in Markdown</a><a href="../#contact">Get in touch</a></div></footer>
</div></body></html>
"""


def list_item(note, n):
    return f"""<li><span class="series-index" aria-hidden="true">{n:02d}</span><div>
<h2><a href="{note['slug']}.html">{escape(note['title'])}</a></h2>
<p>{escape(note['dek'])}</p></div></li>"""


OUT.mkdir(parents=True, exist_ok=True)
items = "".join(list_item(note, n) for n, note in enumerate(NOTES, 1))
index_body = f"""<p class="meta">Hivemill · Field notes</p><h1>{SERIES}</h1>
<p class="standfirst">{INTRO}</p><ol class="series-list">{items}</ol>
<aside class="article-aside"><h2>Where the numbers come from</h2><p>My review covers 23 October to 27 November 2026 and includes 2,223 tasks, 75 goals and 56 recorded lessons. The lessons table stops on 10 November. For later incidents I used session accounts, pull requests and logs. Each post names the record behind its figures.</p></aside>"""
index_data = {"@type": "CollectionPage", "name": SERIES, "description": INTRO, "hasPart": [
    {"@type": "BlogPosting", "headline": n["title"], "url": n["slug"] + ".html"} for n in NOTES]}
(OUT / "index.html").write_text(page(SERIES, INTRO, index_body, index_data))

for i, note in enumerate(NOTES):
    title, slug = note["title"], note["slug"]
    links = "".join(f'<a href="{escape(url)}">{escape(label)}</a>' for label, url in note["links"])
    paras = "".join(f"<p>{escape(p)}</p>" for p in note["paragraphs"])
    following = NOTES[i+1] if i+1 < len(NOTES) else None
    next_link = (f'<a rel="next" href="{following["slug"]}.html">Next · {escape(following["title"])}</a>'
                 if following else '<a href="index.html">Return to the series</a>')
    md_url = slug + ".txt"
    alternate = f'<link rel="alternate" type="text/plain" href="{md_url}" title="Article in Markdown">'
    body = f"""<p class="meta"><a href="index.html">{SERIES}</a> · {i+1} of {len(NOTES)}</p>
<h1>{escape(title)}</h1><p class="byline">Seva Brekelov</p><p class="standfirst">{escape(note['dek'])}</p>
<div class="article-copy">{paras}</div>
<aside class="article-aside"><h2>Sources</h2><p>{escape(note['record'])}</p><div class="textlinks">{links}</div></aside>
<div class="article-sources">{next_link}<a href="{md_url}">Read in Markdown</a></div>"""
    data = {"@type": "BlogPosting", "headline": title, "description": note["dek"], "inLanguage": "en",
            "author": {"@type": "Person", "@id": "/#seva", "name": "Seva Brekelov", "url": "/"},
            "isPartOf": {"@type": "CreativeWorkSeries", "name": SERIES, "url": "index.html"}}
    (OUT / (slug + ".html")).write_text(page(title, note["dek"], body, data, alternate))
    markdown = [f"# {title}", f"Seva Brekelov · [{SERIES}](index.html) · {i+1} of {len(NOTES)}",
                note["dek"], *note["paragraphs"], "## Sources", note["record"]]
    markdown += [f"- [{label}]({url})" for label, url in note["links"]]
    (OUT / md_url).write_text("\n\n".join(markdown) + "\n")
