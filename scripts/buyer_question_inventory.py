"""Reconcile the original buyer questions and positive search-volume estimates."""

import argparse
import html
import json
import re
import unicodedata
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
WORKBOOKS = ROOT.parent / "outputs/short-term-rental-research"

# Existing pages that answer the same specific question even when titled differently.
DIRECT = {
    "/buy-a-short-term-rental/": (
        "How do I buy my first short-term rental?",
        "how to buy a short term rental property",
    ),
    "/blog/how-to-buy-first-airbnb/": (
        "how to buy an airbnb property",
        "how do i buy an airbnb property",
    ),
    "/airbnb-investment-property/": ("how to buy an airbnb investment property",),
    "/blog/is-airbnb-still-profitable/": (
        "are airbnbs profitable",
        "is airbnb still profitable",
        "is airbnb still worth it",
        "is owning an airbnb profitable",
        "Are Airbnbs still profitable in 2026?",
        "Is Airbnb still worth it in 2026?",
    ),
    "/blog/airbnb-insurance-guide/": (
        "What insurance do I need for my Airbnb?",
        "Does homeowners insurance cover Airbnb use?",
        "does homeowners insurance cover airbnb",
    ),
    "/blog/llc-for-short-term-rental/": (
        "Do I need an LLC to run an Airbnb?",
        "do i need an llc for airbnb",
        "Should I buy a short-term rental in my name or through an LLC?",
    ),
    "/blog/airbnb-cash-on-cash-return/": (
        "How do I calculate cash-on-cash return for a short-term rental?",
    ),
    "/blog/buy-str-with-seller-financing/": (
        "Can I use seller financing to buy an existing Airbnb?",
    ),
    "/blog/second-home-loan-rental-intent/": (
        "Can I buy an Airbnb with a second-home mortgage?",
    ),
    "/blog/second-home-vs-investment-property/": (
        "Is it better to buy a vacation home or an investment property for Airbnb?",
    ),
    "/blog/dscr-loans-for-airbnb/": (
        "Can I qualify for a DSCR loan using projected Airbnb income?",
    ),
    "/blog/cost-segregation-airbnb/": (
        "Does cost segregation make sense when buying a short-term rental?",
    ),
    "/underwriting/permit-transfer/": (
        "Can a short-term rental permit transfer to a new owner?",
        "Can an existing Airbnb lose its permit when it sells?",
    ),
    "/underwriting/break-even-occupancy/": (
        "How do I calculate break-even occupancy for an Airbnb?",
    ),
    "/underwriting/seller-financials/": (
        "How do I verify Airbnb income before buying a property?",
        "What documents should I request from the seller of a vacation rental?",
    ),
    "/revenue-projections/": (
        "How do I estimate Airbnb revenue before making an offer?",
        "how to estimate airbnb income",
    ),
    "/best-cities-airbnb-investment-2026/": (
        "What are the best places to buy a short-term rental?",
        "where is the best place to buy an airbnb",
    ),
}

TOPICS = (
    ("Ownership and taxes", r"\b(tax|llc|write off|deduct)\b"),
    ("Insurance and risk", r"\b(insurance|property damage)\b"),
    ("Rules and permits", r"\b(permit|primary residence|considered a short term rental)\b|can you airbnb (a|in)"),
    ("Financing", r"\b(heloc|finance|down payment|no money)\b"),
    ("Due diligence and closing", r"\b(transfer|value)\b"),
    ("Revenue and expenses", r"\b(charge|charges|calculate|occupancy|roi|cost|cap rate|make|estimate)\b"),
    ("Market selection", r"\bwhere\b"),
    ("Finding properties", r"\bfind properties\b"),
)

RANKED_MARKETS = {"las vegas": "Las Vegas, NV", "miami": "Miami, FL", "orlando": "Orlando, FL"}


def normalized(text):
    return "".join(ch for ch in unicodedata.normalize("NFKC", text).casefold() if ch.isalnum())


def worksheet(workbook, index, header):
    with ZipFile(workbook) as source:
        shared_strings = []
        if "xl/sharedStrings.xml" in source.namelist():
            shared = ElementTree.fromstring(source.read("xl/sharedStrings.xml"))
            shared_strings = ["".join(child.itertext()) for child in shared]
        sheet = ElementTree.fromstring(source.read(f"xl/worksheets/sheet{index}.xml"))
    columns = {}
    for row in sheet.findall(".//{*}row"):
        cells = {}
        for cell in row.findall("{*}c"):
            column = re.match(r"[A-Z]+", cell.attrib["r"]).group()
            value = cell.findtext("{*}v")
            if cell.get("t") == "s":
                value = shared_strings[int(value)]
            elif cell.get("t") == "inlineStr":
                value = "".join(cell.find("{*}is").itertext())
            cells[column] = value
        if header in cells.values():
            columns = {column: name for column, name in cells.items() if name}
        elif columns and cells.get("A"):
            yield {name: cells.get(column) for column, name in columns.items()}
    if not columns:
        raise ValueError(f"Missing header {header!r} in {workbook.name}, sheet {index}")


def market_and_topic(question):
    market = next((label for phrase, label in RANKED_MARKETS.items() if question.endswith(f" in {phrase}")), None)
    topic = next((label for label, pattern in TOPICS if re.search(pattern, question)), "Investment fundamentals")
    return market, topic


def existing_titles():
    """Index exact normalized H1 text only when its public canonical is unambiguous."""
    titles = defaultdict(set)
    for page in ROOT.rglob("index.html"):
        if any(part in {"node_modules", "public", "nick-korom-site", "_gen", "buyer-questions"}
               for part in page.relative_to(ROOT).parts):
            continue
        path = "/" + page.parent.relative_to(ROOT).as_posix().strip("./") + "/"
        if page.parent == ROOT:
            path = "/"
        source = page.read_text(encoding="utf-8")
        if not re.search(r'<link\b[^>]*\brel=["\']canonical["\'][^>]*\bhref=["\']'
                         + re.escape(f"https://www.bnbaccelerator.com{path}") + r'["\']', source, re.I):
            continue
        match = re.search(r"<h1\b[^>]*>(.*?)</h1>", source, re.I | re.S)
        if match:
            title = html.unescape(re.sub(r"<[^>]*>", "", match.group(1))).strip()
            titles[normalized(title)].add(path)
    return {title: next(iter(paths)) for title, paths in titles.items() if len(paths) == 1}


def inventory(original, ranked):
    records = {}
    original_rows = list(worksheet(original, 1, "Question"))
    ranked_rows = list(worksheet(ranked, 2, "Search phrase"))
    if len(original_rows) != 1000 or len(ranked_rows) != 79:
        raise ValueError(f"Expected 1000 original and 79 ranked, got {len(original_rows)} and {len(ranked_rows)}")
    for row in original_rows:
        question = row["Question"]
        key = normalized(question)
        if key in records:
            raise ValueError(f"Duplicate original question: {question}")
        records[key] = {
            "question": question,
            "topic": row["Topic"],
            "market": row["U.S. market"],
            "volume": None,
            "existing": None,
            "evidence": row["Evidence"],
            "search_seed": row["Google search seed"],
            "ranked_phrase": None,
            "google_autocomplete": None,
            "lookup_method": None,
            "volume_source": None,
        }
    for row in ranked_rows:
        phrase = row["Search phrase"]
        key = normalized(phrase)
        market, topic = market_and_topic(phrase)
        record = records.setdefault(key, {
            "question": phrase,
            "topic": topic,
            "market": market,
            "existing": None,
            "evidence": None,
            "search_seed": None,
        })
        if record.get("volume") is not None:
            raise ValueError(f"Duplicate ranked question: {phrase}")
        record.update(
            volume=int(row["Avg. U.S. searches / mo."]),
            ranked_phrase=phrase,
            google_autocomplete=row["Google Autocomplete"],
            lookup_method=row["Lookup method"],
            volume_source=row["Source URL"],
        )
    direct = {}
    for path, questions in DIRECT.items():
        if not (ROOT / path.strip("/") / "index.html").is_file():
            raise ValueError(f"Existing route missing: {path}")
        for question in questions:
            key = normalized(question)
            if key not in records or key in direct:
                raise ValueError(f"Unknown or duplicate hand-mapped question: {question}")
            direct[key] = path
    titles = existing_titles()
    for key, record in records.items():
        record["existing"] = titles.get(key) or direct.get(key)
    return list(records.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", type=Path, default=WORKBOOKS / "short-term-rental-buyer-questions.xlsx")
    parser.add_argument("--ranked", type=Path, default=WORKBOOKS / "short-term-rental-questions-with-search-estimates.xlsx")
    parser.add_argument("--output", type=Path, default=ROOT / "content/buyer-question-inventory.json")
    args = parser.parse_args()
    records = inventory(args.original, args.ranked)
    args.output.write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    mapped = sum(record["existing"] is not None for record in records)
    print(f"{len(records)} unique questions, {mapped} existing page matches")


if __name__ == "__main__":
    main()
