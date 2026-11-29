"""Count visible editorial words in a page’s main content."""

import re
from html.parser import HTMLParser

WORD = re.compile(r"[^\W_]+(?:[’'-][^\W_]+)*", re.UNICODE)
VOID = set("area base br col embed hr img input link meta param source track wbr".split())
CHROME = set("nav footer script style template noscript svg form button aside".split())
CONTENT = set("p li td th dt dd blockquote figcaption h1 h2 h3 h4 h5 h6".split())


class EditorialText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.count = 0
        self.seen = set()
        self.main = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in VOID:
            return
        opened = self.stack[-1] if self.stack else ("", False, False)
        in_main = opened[1] or tag == "main" or attrs.get("role") == "main"
        blocked = (opened[2] or tag in CHROME or "hidden" in attrs
                   or attrs.get("aria-hidden") == "true"
                   or any(token in attrs.get("class", "").lower() for token in
                          ("site-header", "site-footer", "breadcrumb", "related-links", "disclaimer", "cookie-banner")))
        self.main |= in_main
        self.stack.append((tag, in_main, blocked))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if not self.stack or not self.stack[-1][1] or self.stack[-1][2]:
            return
        tags = {tag for tag, _, _ in self.stack}
        if not tags.intersection(CONTENT) or "a" in tags:
            return
        words = WORD.findall(data)
        key = " ".join(word.casefold() for word in words)
        if key and key not in self.seen:
            self.seen.add(key)
            self.count += len(words)



def count_editorial_words(html):
    parser = EditorialText()
    parser.feed(html)
    parser.close()
    return parser.count
