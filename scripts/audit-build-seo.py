#!/usr/bin/env python3
"""Sweep an entire static build for on-page SEO regressions.

Run AFTER the site build, from the repo root:

    python3 audit-build-seo.py            # defaults to ./dist
    python3 audit-build-seo.py build      # custom output dir

Asserts, for every generated page:
  * exactly one <h1>
  * a <link rel="canonical"> is present
  * every JSON-LD block parses as JSON
  * every site-absolute internal link resolves to a generated file
  * local fragments point to IDs on the destination page
  * every hreflang alternate resolves to a generated file

Asserts, for every blog post source file (src/content/blog{,-en,-de}/):
  * every other locale has a declared translation whose slug exists in
    that locale's collection
  * the relation is reciprocal (the sibling points back)

Exits non-zero and prints a report when anything fails, so it can gate CI.

Why a whole-build sweep instead of spot checks: per-page grepping misses the
pages you did not think to check, which is exactly where locale-prefixed or
newly templated routes break.
"""
import glob
import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

OUT = sys.argv[1] if len(sys.argv) > 1 else "dist"

LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>', re.S)
H1 = re.compile(r"<h1[^>]*>")
CANON = re.compile(r'rel="canonical"')
HREF = re.compile(r'href="(/[^"]*)"')
LINK_TAG = re.compile(r"<link\b[^>]*>", re.I)
FM = re.compile(r"\A---\s*\n(.*?)\n---", re.S)
TRANSLATIONS_BLOCK = re.compile(r"^translations:\s*$\n((?:^[ \t]+\w+:.*$\n?)+)", re.M)
TRANSLATION_ENTRY = re.compile(r'^\s+(\w+):\s*"([^"]+)"\s*$', re.M)

# Locale -> markdown source dir (relative to the repo root, i.e. the parent
# of this script's directory) holding that locale's blog collection.
BLOG_SOURCE_DIRS = {
    "es": os.path.join("src", "content", "blog"),
    "en": os.path.join("src", "content", "blog-en"),
    "de": os.path.join("src", "content", "blog-de"),
}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class PageAnchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.fragment_links = set()

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.ids.add(attributes["id"])
        href = attributes.get("href") or ""
        if tag == "a" and "#" in href and href.startswith(("/", "#")) and not href.startswith("//"):
            self.fragment_links.add(href)


def built_file(out: str, link: str):
    """Return a generated file for a site-absolute link."""
    clean = link.split("#")[0].split("?")[0]
    if not clean or clean == "/":
        clean = "/index.html"
    candidates = [
        os.path.join(out, clean.lstrip("/")),
        os.path.join(out, clean.strip("/"), "index.html"),
    ]
    return next((candidate for candidate in candidates if os.path.isfile(candidate)), None)


def resolves_url(out: str, url: str) -> bool:
    """An absolute (https://host/path/) URL resolves if its path maps to a built file."""
    path = re.sub(r"^[a-zA-Z][a-zA-Z0-9+.-]*://[^/]*", "", url)
    return built_file(out, path if path.startswith("/") else "/" + path) is not None


def read_translations(md_path: str) -> dict:
    """Parse the `translations:` frontmatter block of a post, if any."""
    text = open(md_path, encoding="utf-8").read()
    match = FM.match(text)
    if not match:
        return {}
    block = TRANSLATIONS_BLOCK.search(match.group(1))
    if not block:
        return {}
    return dict(TRANSLATION_ENTRY.findall(block.group(1)))


def audit_post_translations() -> "list[tuple[str, str]]":
    """Check existence + reciprocity of blog `translations` links.

    Returns a list of (file, problem) failures.
    """
    failures = []
    declared: dict = {}  # (locale, slug) -> translations dict
    for locale, rel_dir in BLOG_SOURCE_DIRS.items():
        posts = sorted(glob.glob(os.path.join(ROOT, rel_dir, "*.md")))
        for post in posts:
            slug = os.path.splitext(os.path.basename(post))[0]
            declared[(locale, slug)] = read_translations(post)

    for (locale, slug), translations in sorted(declared.items()):
        for missing in sorted(BLOG_SOURCE_DIRS.keys() - {locale} - translations.keys()):
            failures.append((f"{locale}/{slug}", f"missing translations.{missing}"))
        for target_locale, target_slug in sorted(translations.items()):
            if target_locale not in BLOG_SOURCE_DIRS:
                failures.append(
                    (f"{locale}/{slug}", f"unknown translations locale: {target_locale}")
                )
                continue
            sibling = os.path.join(ROOT, BLOG_SOURCE_DIRS[target_locale], target_slug + ".md")
            if not os.path.exists(sibling):
                failures.append(
                    (
                        f"{locale}/{slug}",
                        f"translations.{target_locale} points at missing post: {target_slug}",
                    )
                )
                continue
            back = declared.get((target_locale, target_slug), {})
            if back.get(locale) != slug:
                failures.append(
                    (
                        f"{locale}/{slug}",
                        f"translations.{target_locale}={target_slug} is not reciprocal "
                        f"(sibling points {locale}={back.get(locale)!r})",
                    )
                )
    return failures


def main() -> int:
    pages = sorted(glob.glob(os.path.join(OUT, "**", "index.html"), recursive=True))
    if not pages:
        print(f"no pages found under {OUT}/ — did the build run?")
        return 1

    pages_by_path = {page: open(page, encoding="utf-8").read() for page in pages}
    not_found = os.path.join(OUT, "404.html")
    if os.path.isfile(not_found):
        pages_by_path[not_found] = open(not_found, encoding="utf-8").read()

    anchors = {}
    for page, html in pages_by_path.items():
        anchors[page] = PageAnchors()
        anchors[page].feed(html)

    failures = []
    for page, html in pages_by_path.items():

        headings = H1.findall(html)
        if len(headings) != 1:
            failures.append((page, f"expected 1 <h1>, found {len(headings)}"))

        if not CANON.search(html):
            failures.append((page, "missing rel=canonical"))

        for block in LD.findall(html):
            try:
                json.loads(block)
            except Exception as exc:  # noqa: BLE001 - report any parse failure
                failures.append((page, f"invalid JSON-LD: {exc}"))

        for link in sorted({m for m in HREF.findall(html)}):
            if not link.startswith("//") and not built_file(OUT, link):
                failures.append((page, f"broken internal link: {link}"))

        for link in sorted(anchors[page].fragment_links):
            url = urlsplit(link)
            destination = built_file(OUT, url.path) if url.path else page
            if url.fragment and destination in anchors and unquote(url.fragment) not in anchors[destination].ids:
                failures.append((page, f"missing fragment target: {link}"))

        for tag in LINK_TAG.findall(html):
            if 'rel="alternate"' not in tag or "hreflang=" not in tag:
                continue
            href = re.search(r'href="([^"]+)"', tag)
            lang = re.search(r'hreflang="([^"]+)"', tag)
            if href and not resolves_url(OUT, href.group(1)):
                failures.append(
                    (
                        page,
                        f"broken hreflang alternate "
                        f"hreflang={lang.group(1) if lang else '?'}: {href.group(1)}",
                    )
                )

    for source, problem in audit_post_translations():
        failures.append((f"source:{source}", problem))

    print(f"pages audited: {len(pages_by_path)}")
    if failures:
        print(f"problems: {len(failures)}")
        for page, problem in failures:
            print(f"  {page}: {problem}")
        return 1
    print("problems: none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
