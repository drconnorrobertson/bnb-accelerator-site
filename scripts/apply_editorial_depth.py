"""Insert authored, route-specific editorial sections in the public release."""

import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

from editorial_word_count import count_editorial_words

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- editorial-depth:start -->"
END = "<!-- editorial-depth:end -->"
CANONICAL_HOST = "https://www.bnbaccelerator.com"


def enrich(public):
    registry = ROOT / "content/editorial-depth.json"
    articles = json.loads(registry.read_text(encoding="utf-8"))
    for route, filename in articles.items():
        if (not route.startswith("/") or not route.endswith("/")
                or urlsplit(route).query or urlsplit(route).fragment
                or ".." in Path(route).parts):
            raise ValueError(f"Invalid editorial route: {route}")
        if Path(filename).name != filename or not filename.endswith(".fragment"):
            raise ValueError(f"Invalid editorial source: {filename}")
        destination = public / route.strip("/") / "index.html"
        fragment = (ROOT / "content" / filename).read_text(encoding="utf-8").strip()
        if not fragment.startswith(("<section ", "<section>")) or not fragment.endswith("</section>"):
            raise ValueError(f"Expected an editorial section in {filename}")
        html = destination.read_text(encoding="utf-8")
        canonical = f'<link rel="canonical" href="{CANONICAL_HOST}{route}">'
        if canonical not in html:
            raise ValueError(f"Unexpected canonical URL for {route}")
        before, marker, marked = html.partition(START)
        if marker:
            _, end_marker, after = marked.partition(END)
            if not end_marker:
                raise ValueError(f"Unclosed editorial section in {route}")
            html = before + after
        if route == "/proformas/":
            archive = "<!-- screening-archive:start -->"
            if html.count(archive) != 1:
                raise ValueError("Expected one curated pro forma archive")
            jump = '<p><a href="#proforma-deal-screening">How to screen a short-term rental deal</a></p>'
            panel_end = "</section><!-- curated-evidence:end -->"
            if html.count(panel_end) != 1:
                raise ValueError("Expected one selected pro forma evidence panel")
            if jump not in html:
                html = html.replace(panel_end, jump + panel_end, 1)
            insertion = html.index(archive)
        else:
            insertion = html.rfind("</main>")
        if insertion == -1:
            raise ValueError(f"No main content region at {route}")
        html = html[:insertion] + START + fragment + END + html[insertion:]
        words = count_editorial_words(html)
        if words < 2000:
            raise ValueError(f"Editorial depth is below 2,000 words at {route} ({words})")
        destination.write_text(html, encoding="utf-8")
    print(f"Editorial depth sections applied to {len(articles)} canonical routes.")


if __name__ == "__main__":
    enrich(Path(sys.argv[1] if len(sys.argv) > 1 else "public"))
