#!/usr/bin/env python3
from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
HTML_FILES = [ROOT / "index.html", ROOT / "privacy/index.html", ROOT / "support/index.html"]
BLOCKING_PLACEHOLDERS = ("SUPPORT_EMAIL_REQUIRED", "PUBLISHER_NAME_REQUIRED")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.has_title = False
        self.has_description = False
        self.has_viewport = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "title":
            self.has_title = True
        if tag == "meta" and values.get("name") == "description" and values.get("content"):
            self.has_description = True
        if tag == "meta" and values.get("name") == "viewport" and values.get("content"):
            self.has_viewport = True
        if tag in ("a", "link") and values.get("href"):
            self.links.append(values["href"])


def local_target(page, href):
    if href.startswith(("https://", "http://", "mailto:", "#")):
        return None
    target = (page.parent / href.split("#", 1)[0]).resolve()
    if href.endswith("/") or target.is_dir():
        target /= "index.html"
    return target


errors = []
for page in HTML_FILES:
    if not page.is_file():
        errors.append(f"missing required page: {page.relative_to(ROOT)}")
        continue
    parser = PageParser()
    parser.feed(page.read_text(encoding="utf-8"))
    for field, present in (("title", parser.has_title), ("description", parser.has_description), ("viewport", parser.has_viewport)):
        if not present:
            errors.append(f"{page.relative_to(ROOT)}: missing {field}")
    for href in parser.links:
        target = local_target(page, href)
        if target is not None and not target.exists():
            errors.append(f"{page.relative_to(ROOT)}: broken local link {href}")

all_text = "\n".join(path.read_text(encoding="utf-8") for path in HTML_FILES if path.exists())
present_placeholders = [value for value in BLOCKING_PLACEHOLDERS if value in all_text]
if present_placeholders:
    errors.append("publishing blocked by unresolved placeholders: " + ", ".join(present_placeholders))
if "Restore Purchases" not in (ROOT / "support/index.html").read_text(encoding="utf-8"):
    errors.append("support page is missing Restore Purchases guidance")
if "do not collect personal data" not in (ROOT / "privacy/index.html").read_text(encoding="utf-8"):
    errors.append("privacy page is missing the no-data-collection statement")

if errors:
    print("Site validation found blocking issues:")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)

print("Site validation passed: required pages, metadata, links, contacts, and release statements are ready.")
