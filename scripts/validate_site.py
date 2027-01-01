#!/usr/bin/env python3
"""Check local href, src, srcset, video poster, and object data references."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


class AssetReferenceParser(HTMLParser):
    """Collect local-resource attributes from an HTML document."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.references: list[tuple[str, str]] = []

    @staticmethod
    def _srcset_urls(value: str) -> list[str]:
        """Extract candidate URLs while preserving commas inside data URLs."""
        urls: list[str] = []
        index = 0

        while index < len(value):
            # Skip separators and ASCII whitespace before the next candidate.
            while index < len(value) and (value[index].isspace() or value[index] == ","):
                index += 1
            if index >= len(value):
                break

            start = index
            while index < len(value) and not value[index].isspace():
                index += 1

            url = value[start:index].rstrip(",")
            if url:
                urls.append(url)

            # Skip descriptors (for example, 1x or 800w) through the next
            # comma. Commas inside a parenthesized descriptor are not separators.
            parentheses = 0
            while index < len(value):
                char = value[index]
                if char == "(":
                    parentheses += 1
                elif char == ")" and parentheses:
                    parentheses -= 1
                elif char == "," and parentheses == 0:
                    index += 1
                    break
                index += 1

        return urls

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for attribute, value in attrs:
            if not value:
                continue
            if attribute in {"href", "src"}:
                self.references.append((attribute, value.strip()))
            elif attribute == "srcset":
                self.references.extend(
                    ("srcset", candidate) for candidate in self._srcset_urls(value)
                )
            elif attribute == "poster" and tag == "video":
                self.references.append(("poster", value.strip()))
            elif attribute == "data" and tag == "object":
                self.references.append(("data", value.strip()))


def validate_site(root: Path) -> list[str]:
    """Return validation errors for local assets referenced by root HTML files."""
    root = root.resolve()
    html_files = sorted(root.glob("*.html"))
    if not html_files:
        return [f"No root-level HTML files found in {root}"]

    issues: list[str] = []

    for html_file in html_files:
        parser = AssetReferenceParser()
        try:
            parser.feed(html_file.read_text(encoding="utf-8"))
            parser.close()
        except (OSError, UnicodeError) as error:
            issues.append(f"{html_file.relative_to(root)}: cannot read HTML ({error})")
            continue

        for attribute, reference in parser.references:
            parsed = urlsplit(reference)

            # External URLs, mail links, page fragments, and query-only links
            # are not files that this repository can validate locally.
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue

            relative_path = unquote(parsed.path)
            candidate = (
                root / relative_path.lstrip("/")
                if relative_path.startswith("/")
                else html_file.parent / relative_path
            )

            try:
                candidate = candidate.resolve()
                candidate.relative_to(root)
            except (OSError, ValueError):
                issues.append(
                    f"{html_file.relative_to(root)}: {attribute} escapes the site root: {reference}"
                )
                continue

            if candidate.is_dir():
                candidate = candidate / "index.html"

            if not candidate.is_file():
                issues.append(
                    f"{html_file.relative_to(root)}: missing local {attribute}: {reference}"
                )

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.cwd(),
        help="site repository root (default: current directory)",
    )
    args = parser.parse_args()

    issues = validate_site(args.root)
    if issues:
        print("Static site validation failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print("Static site validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
