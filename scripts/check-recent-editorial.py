"""Guard contextual reader journeys after all release-time content transforms.

This test checks the generated HTML, not editorial input files. It does not
test Google indexing, browser rendering or the submission of any lead form.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
import json
import re
import sys

HOST = "https://www.bnbaccelerator.com"
ROOT = Path(sys.argv[1])
def clean(s):
    return " ".join(s.split())

class Page(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.main = 0
        self.main_count = 0
        self.main_ids = []
        self.main_text = []
        self.links = []
        self.ids = []
        self.canon = []
        self.robots = []
        self.in_script = False
        self.in_style = False
        self.first_link = None
        self.feed(html)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.main += 1
            self.main_count += 1
            self.main_ids.append((a.get("id"), a.get("tabindex")))
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "a" and a.get("href"):
            if self.first_link is None:
                self.first_link = a["href"]
            if self.main and not self.in_script and not self.in_style:
                self.links.append(a["href"])
        if tag == "link" and a.get("rel") == "canonical":
            self.canon.append(a.get("href"))
        if tag == "meta" and a.get("name") == "robots":
            self.robots.append(a.get("content", ""))
        if tag == "script":
            self.in_script = True
        if tag == "style":
            self.in_style = True

    def handle_endtag(self, tag):
        if tag == "main":
            self.main -= 1
        if tag == "script":
            self.in_script = False
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.main and not self.in_script and not self.in_style:
            self.main_text.append(data)

def route_file(route):
    path = ROOT / unquote(route).lstrip("/")
    return path if route.endswith(".html") else path / "index.html"

def read(route):
    html = route_file(route).read_text(encoding="utf-8")
    p = Page(html)
    assert p.canon == [HOST + route], (route, p.canon)
    assert not any("noindex" in r.lower() for r in p.robots), route
    return html, p

def objects(value):
    if isinstance(value, list):
        for v in value:
            yield from objects(v)
    elif isinstance(value, dict):
        yield value
        for v in value.values():
            if isinstance(v, (dict, list)):
                yield from objects(v)

def check_faq(route, count):
    html, page = read(route)
    data = [obj for raw in re.findall(r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html, re.S)
            for obj in objects(json.loads(raw)) if obj.get("@type") == "FAQPage"]
    assert len(data) == 1, (route, "FAQPage count")
    qs = data[0]["mainEntity"]
    assert len(qs) == count, (route, "FAQ count")
    main_text = clean(" ".join(page.main_text))
    for q in qs:
        assert clean(q["name"]) in main_text, (route, q["name"])
        # Link insertion may split a word-punctuation pair across tags.
        answer = clean(q["acceptedAnswer"]["text"])
        def compact(t):
            return re.sub(r"\s+", "", t)
        assert compact(answer) in compact(main_text), (route, q["name"], "answer missing")

def check_link(source, target):
    _, p = read(source)
    absolute = HOST + target
    assert absolute in {urljoin(HOST + source, href) for href in p.links}, (source, target, "main link missing")
    parts = urlsplit(absolute)
    _, dest = read(parts.path)
    if parts.fragment:
        assert dest.ids.count(unquote(parts.fragment)) == 1, (source, target, "missing or duplicate fragment")

PAIRS = [
  [
    "/compare/the-short-term-shop-pricing/",
    "/tools/first-str-purchase-budget/"
  ],
  [
    "/compare/the-short-term-shop-pricing/",
    "/guides/str-service-responsibility-matrix/"
  ],
  [
    "/compare/the-short-term-shop-pricing/",
    "/pricing/"
  ],
  [
    "/compare/avery-carl-short-term-shop/",
    "/compare/the-short-term-shop-pricing/#buyer-cash-example"
  ],
  [
    "/tools/first-str-purchase-budget/",
    "/compare/the-short-term-shop-pricing/#buyer-cash-example"
  ],
  [
    "/blog/case-study-breakdown-80-nights-21-days/",
    "/guides/reading-str-case-study-results/"
  ],
  [
    "/blog/case-study-breakdown-80-nights-21-days/",
    "/blog/reconcile-airbnb-payout-export/"
  ],
  [
    "/blog/case-study-breakdown-80-nights-21-days/",
    "/blog/str-purchase-to-launch-timeline/"
  ],
  [
    "/guides/reading-str-case-study-results/",
    "/blog/case-study-breakdown-80-nights-21-days/"
  ]
]
PAIRS += [
  [
    "/resources/first-90-days-str-cash-reserve/",
    "/tools/first-str-purchase-budget/"
  ],
  [
    "/resources/first-90-days-str-cash-reserve/",
    "/blog/first-90-days-airbnb-launch/"
  ],
  [
    "/resources/first-90-days-str-cash-reserve/",
    "/blog/str-cash-reserves-seasonality/"
  ],
  [
    "/resources/first-90-days-str-cash-reserve/",
    "/short-term-rental-investment-service/"
  ],
  [
    "/blog/str-cash-reserves-seasonality/",
    "/resources/first-90-days-str-cash-reserve/#launch-cash-example"
  ]
]
PAIRS += [
  [
    "/guides/str-service-responsibility-matrix/",
    "/guides/str-deal-evidence-register/"
  ],
  [
    "/guides/str-service-responsibility-matrix/",
    "/pricing/"
  ],
  [
    "/guides/str-service-responsibility-matrix/",
    "/tools/first-str-purchase-budget/"
  ],
  [
    "/guides/str-service-responsibility-matrix/",
    "/apply/"
  ],
  [
    "/short-term-rental-investment-service/",
    "/guides/str-service-responsibility-matrix/#failed-purchase-cash-handoff"
  ]
]
PAIRS.append(["/pricing/","/guides/str-service-responsibility-matrix/#failed-purchase-cash-handoff"])
PAIRS += [["/blog/how-to-choose-str-market/","/blog/str-market-research-tools/"],["/blog/how-to-choose-str-market/","/tools/first-str-purchase-budget/"],["/blog/how-to-choose-str-market/","/tools/str-downside-calculator/"],["/blog/how-to-choose-str-market/","/guides/str-deal-evidence-register/"],["/blog/how-to-choose-str-market/","/short-term-rental-investment-service/"],["/blog/str-market-research-tools/","/blog/how-to-choose-str-market/#market-cash-comparison"]]
PAIRS += [["/buy-a-short-term-rental/vendor-quote-comparison/","/blog/str-purchase-to-launch-timeline/"],["/buy-a-short-term-rental/vendor-quote-comparison/","/tools/first-str-purchase-budget/"],["/buy-a-short-term-rental/vendor-quote-comparison/","/guides/str-deal-evidence-register/"],["/buy-a-short-term-rental/vendor-quote-comparison/","/apply/"],["/faq/client-questions/purchase-readiness/","/buy-a-short-term-rental/vendor-quote-comparison/#launch-quote-expiration"]]
for source, target in PAIRS:
    check_link(source, target)

check_faq("/compare/the-short-term-shop-pricing/", 4)


# Confirm the primary reader journeys still have a focusable skip destination.
for route, main_id in [["/resources/first-90-days-str-cash-reserve/","main"],["/pricing/","main"],["/short-term-rental-investment-service/","main"],["/guides/str-service-responsibility-matrix/","main"]]:
    _, page = read(route)
    assert page.main_count == 1 and page.main == 0, (route, "main landmark")
    assert page.main_ids == [(main_id, "-1")], (route, page.main_ids)
    assert page.ids.count(main_id) == 1 and page.first_link == "#" + main_id, (route, "skip link")
print("Recent editorial release checks passed: 31 contextual links, 4 FAQ answers and 4 main landmarks.")
