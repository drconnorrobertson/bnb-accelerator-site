#!/usr/bin/env python3
"""Refresh only the eight reviewed owners; preserve the shared design shell."""
from pathlib import Path
import re
import tpl
from buyer_intent import PAGES, REVIEWED
from refresh_buyer_evidence import save

ROOT = Path(__file__).resolve().parents[1]
RECENT_GUIDE_REVISIONS = {
    '/guides/str-investment/beach-house/furnishing-budget/': '2026-12-10',
    '/blog/airbnb-dynamic-pricing-tools/': '2026-11-29',
    '/blog/airbnb-pricing-tool-test/': '2026-11-29',
    '/blog/airbnb-pricing-tool-rollback-plan/': '2026-11-29',
    '/design/': '2026-11-29',
    '/buy-a-short-term-rental/': '2026-11-29',
    '/buy-a-short-term-rental/vendor-quote-comparison/': '2026-11-29',
    '/blog/furnishing-budget-by-bedroom-count/': '2026-11-29',
}


def main():
    for route in PAGES:
        assert (ROOT / route.strip('/') / 'index.html').is_file(), route
        save(route, tpl.page(title='', description='', path=route, body=''))
    for path in ROOT.glob('sitemap-*.xml'):
        def stamp(match):
            block = match.group()
            location = re.search(r'<loc>(.*?)</loc>', block).group(1)
            route = location.removeprefix(tpl.SITE)
            revision = RECENT_GUIDE_REVISIONS.get(route)
            if revision:
                published = re.search(r'<lastmod>(.*?)</lastmod>', block)
                if published:
                    date = max(published[1], revision)
                    return block[:published.start(1)] + date + block[published.end(1):]
                return block.replace('</loc>', f'</loc><lastmod>{revision}</lastmod>', 1)
            if route in PAGES:
                reviewed = PAGES[route].get('modified', REVIEWED)
                return re.sub(r'<lastmod>.*?</lastmod>', f'<lastmod>{reviewed}</lastmod>', block)
            return block
        path.write_text(re.sub(r'<url>.*?</url>', stamp, path.read_text(), flags=re.S))
    print(f'Buyer-intent cohort: {len(PAGES)} existing routes refreshed; no new routes.')


if __name__ == '__main__':
    main()
