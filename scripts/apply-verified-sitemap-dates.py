"""Keep sitemap dates aligned with verified editorial revisions."""

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SITEMAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
VERIFIED_REVISIONS = {
    "https://www.bnbaccelerator.com/buy-a-short-term-rental/listing-screening-scorecard/": "2027-01-01",
    "https://www.bnbaccelerator.com/buy-a-short-term-rental/vendor-quote-comparison/": "2027-01-01",
    "https://www.bnbaccelerator.com/blog/how-to-choose-str-market/": "2027-01-01",
    "https://www.bnbaccelerator.com/guides/str-service-responsibility-matrix/": "2026-12-31",
    "https://www.bnbaccelerator.com/compare/best-str-financing-options/": "2026-12-31",
    "https://www.bnbaccelerator.com/resources/first-90-days-str-cash-reserve/": "2026-12-31",
    "https://www.bnbaccelerator.com/compare/the-short-term-shop-pricing/": "2026-12-30",
    "https://www.bnbaccelerator.com/compare/avery-carl-short-term-shop/": "2026-12-30",
    "https://www.bnbaccelerator.com/blog/case-study-breakdown-80-nights-21-days/": "2026-12-30",
    "https://www.bnbaccelerator.com/guides/reading-str-case-study-results/": "2026-12-30",
    "https://www.bnbaccelerator.com/compare/bnb-accelerator-vs-dream-life-academy/": "2026-12-29",
    "https://www.bnbaccelerator.com/compare/": "2026-12-29",
    "https://www.bnbaccelerator.com/blog/str-mortgage-preapproval-before-property/": "2026-12-29",
    "https://www.bnbaccelerator.com/financing/": "2026-12-29",
    "https://www.bnbaccelerator.com/compare/rabbu-pricing/": "2026-12-28",
    "https://www.bnbaccelerator.com/compare/rabbu/": "2026-12-28",
    "https://www.bnbaccelerator.com/compare/bnb-turnkey-pricing/": "2026-12-28",
    "https://www.bnbaccelerator.com/blog/bnb-accelerator-vs-bnb-turnkey-str-buyer/": "2026-12-28",
    "https://www.bnbaccelerator.com/compare/str-search-pricing/": "2026-12-27",
    "https://www.bnbaccelerator.com/compare/str-search/": "2026-12-27",
    "https://www.bnbaccelerator.com/blog/str-furnished-purchase-supplies-inventory/": "2026-12-27",
    "https://www.bnbaccelerator.com/short-term-rental-acquisition-for-physicians/": "2026-12-26",
    "https://www.bnbaccelerator.com/": "2026-12-25",
    "https://www.bnbaccelerator.com/about/": "2026-12-25",
    "https://www.bnbaccelerator.com/case-studies/": "2027-01-01",
    "https://www.bnbaccelerator.com/research-bnb-accelerator/": "2026-12-25",
    "https://www.bnbaccelerator.com/tools/first-str-purchase-budget/": "2026-12-24",
    "https://www.bnbaccelerator.com/compare/keep-seller-cleaner-vs-hire-new-str/": "2026-12-24",
    "https://www.bnbaccelerator.com/blog/str-first-cleaning-after-closing/": "2026-12-24",
    "https://www.bnbaccelerator.com/guides/str-deal-evidence-register/": "2026-12-23",
    "https://www.bnbaccelerator.com/pricing/": "2026-12-23",
    "https://www.bnbaccelerator.com/blog/last-minute-discount-str/": "2026-12-15",
    "https://www.bnbaccelerator.com/blog/florida-str-investing/": "2026-12-15",
    "https://www.bnbaccelerator.com/markets/gatlinburg/": "2026-12-15",
    "https://www.bnbaccelerator.com/markets/lake-tahoe/": "2026-12-15",
    "https://www.bnbaccelerator.com/markets/scottsdale/": "2026-12-15",
    "https://www.bnbaccelerator.com/markets/sedona/": "2026-12-15",
    "https://www.bnbaccelerator.com/blog/airbnb-pricing-strategy/": "2026-12-15",
    "https://www.bnbaccelerator.com/blog/reconcile-airbnb-payout-export/": "2026-12-15",
    "https://www.bnbaccelerator.com/blog/str-market-saturation/": "2026-12-15",
    "https://www.bnbaccelerator.com/compare/the-short-term-shop-vs-str-search/": "2026-12-15",
    "https://www.bnbaccelerator.com/guides/str-investment/": "2026-12-15",
}


def update_sitemaps(output):
    ET.register_namespace("", SITEMAP)
    ET.register_namespace("image", "http://www.google.com/schemas/sitemap-image/1.1")
    ET.register_namespace("video", "http://www.google.com/schemas/sitemap-video/1.1")
    seen = set()
    pending = []
    for path in sorted(output.glob("sitemap*.xml")):
        tree = ET.parse(path)
        changed = False
        for row in tree.getroot().findall(f"{{{SITEMAP}}}url"):
            url = row.findtext(f"{{{SITEMAP}}}loc")
            revision = VERIFIED_REVISIONS.get(url)
            if revision is None:
                continue
            seen.add(url)
            stamp = row.find(f"{{{SITEMAP}}}lastmod")
            if stamp is None:
                stamp = ET.SubElement(row, f"{{{SITEMAP}}}lastmod")
            if (stamp.text or "") < revision:
                stamp.text = revision
                changed = True
        if changed:
            pending.append((path, tree))
    if missing := VERIFIED_REVISIONS.keys() - seen:
        raise ValueError(f"Verified revision URLs missing from generated sitemaps: {sorted(missing)}")
    for path, tree in pending:
        tree.write(path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    update_sitemaps(Path(sys.argv[1]))
