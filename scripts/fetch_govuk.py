"""Fetch the GOV.UK pages listed in data/public/sources.toml and convert each into a corpus
document in the handbook format (TOML front matter, numbered `## n. Title` sections).

Usage:
    python scripts/fetch_govuk.py [--pack FOLDER]

Writes data/public/documents/<DOC-ID>_v1.0.md, data/public/raw/<DOC-ID>.json (the API response)
and data/public/manifest.csv (source URL, content ID, last update, fetch time, SHA-256 of the
response). With --pack, also writes documents.html to FOLDER: the same documents with their
section labels, for the person writing benchmark questions.

Pages come from the GOV.UK Content API (https://www.gov.uk/api/content/...). Their text is Crown
copyright under the Open Government Licence v3.0. Each guide part, and each second-level heading
within it, becomes one numbered section, so evidence labels look like GOV-101#3.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import hashlib
import html
import json
import re
import tomllib
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "data" / "public"
API = "https://www.gov.uk/api/content"


class _Text(HTMLParser):
    """Turn GOV.UK body HTML into (heading level, text) blocks."""

    def __init__(self) -> None:
        super().__init__()
        self.blocks: list[tuple[str, str]] = []
        self._buf: list[str] = []
        self._kind = "p"
        self._cells: list[str] | None = None

    def _flush(self) -> None:
        text = re.sub(r"\s+", " ", "".join(self._buf)).strip()
        if text:
            self.blocks.append((self._kind, text))
        self._buf = []
        self._kind = "p"

    def handle_starttag(self, tag, attrs):
        if tag in ("h2", "h3", "h4", "p", "li", "tr"):
            self._flush()
            self._kind = {"h2": "h2", "h3": "h3", "h4": "h3", "li": "li", "tr": "tr"}.get(tag, "p")
            if tag == "tr":
                self._cells = []
        elif tag in ("td", "th"):
            self._buf = []
        elif tag == "br":
            self._buf.append(" ")

    def handle_endtag(self, tag):
        if tag in ("td", "th") and self._cells is not None:
            self._cells.append(re.sub(r"\s+", " ", "".join(self._buf)).strip())
            self._buf = []
        elif tag == "tr" and self._cells is not None:
            # Keep empty cells (often the first header cell) so columns stay aligned.
            row = " | ".join(c or "-" for c in self._cells)
            if any(self._cells):
                self.blocks.append(("tr", row))
            self._cells = None
            self._buf = []
            self._kind = "p"
        elif tag in ("h2", "h3", "h4", "p", "li"):
            self._flush()

    def handle_data(self, data):
        self._buf.append(data)

    def close(self):
        super().close()
        self._flush()


def _html(body) -> str:
    if isinstance(body, list):
        for item in body:
            if item.get("content_type") == "text/html":
                return item["content"]
        return ""
    return body or ""


def blocks(body_html: str) -> list[tuple[str, str]]:
    parser = _Text()
    parser.feed(_html(body_html))
    parser.close()
    return parser.blocks


def sections(page: dict) -> list[tuple[str, list[str]]]:
    """(title, lines) per section: one per guide part, split again at each h2."""
    details = page.get("details", {})
    parts = details.get("parts") or [{"title": "Overview", "body": details.get("body", "")}]
    out: list[tuple[str, list[str]]] = []
    for part in parts:
        title, lines = part["title"].strip(), []
        for kind, text in blocks(part.get("body", "")):
            if kind == "h2":
                if lines:
                    out.append((title, lines))
                title, lines = f"{part['title'].strip()}: {text}", []
            elif kind == "h3":
                lines.append(f"**{text}**")
            elif kind == "li":
                lines.append(f"- {text}")
            else:
                lines.append(text)
        if lines:
            out.append((title, lines))
    return out


def to_markdown(doc_id: str, page: dict) -> str:
    # updated_at is the last edit of the page as fetched. public_updated_at only moves on a
    # "major" change, so it can predate the figures on the page (rates for the current year).
    updated = dt.date.fromisoformat(page["updated_at"][:10])
    title = page["title"].strip().replace('"', "'")
    front = "\n".join(
        [
            "+++",
            f'doc_id = "{doc_id}"',
            f'title = "{title}"',
            'version = "1.0"',
            f"effective_date = {updated.isoformat()}",
            'status = "active"',
            'owner = "GOV.UK"',
            'source = "external"',
            "+++",
        ]
    )
    body = [f"# {page['title'].strip()}"]
    for n, (title, lines) in enumerate(sections(page), start=1):
        body.append(f"## {n}. {title}")
        paragraphs, bullets = [], []
        for line in lines:
            if line.startswith("- "):
                bullets.append(line)
            else:
                if bullets:
                    paragraphs.append("\n".join(bullets))
                    bullets = []
                paragraphs.append(line)
        if bullets:
            paragraphs.append("\n".join(bullets))
        body.append("\n\n".join(paragraphs))
    return front + "\n\n" + "\n\n".join(body) + "\n"


def fetch(path: str) -> bytes:
    req = urllib.request.Request(API + path, headers={"User-Agent": "portfolio-benchmark/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def pack_html(docs: list[tuple[str, str]]) -> str:
    parts = [
        "<!DOCTYPE html><html lang='en'><meta charset='utf-8'><title>Benchmark documents</title>",
        "<style>body{font-family:Arial,sans-serif;max-width:860px;margin:2em auto;line-height:1.5}"
        "h1{border-top:3px solid #333;padding-top:1em}.label{color:#555;font-size:.85em;"
        "background:#eee;padding:1px 6px;border-radius:3px}</style>",
        "<p>Documents for writing benchmark questions. Each section has a label such as "
        "<span class='label'>GOV-101#3</span>: use it in the evidence column. Text: GOV.UK, "
        "Crown copyright, Open Government Licence v3.0.</p>",
    ]
    for doc_id, md in docs:
        body = md.split("+++", 2)[2]
        for line in body.strip().splitlines():
            if line.startswith("# "):
                parts.append(f"<h1>{html.escape(doc_id)}: {html.escape(line[2:])}</h1>")
            elif m := re.match(r"## (\d+)\. (.+)", line):
                label = f"{doc_id}#{m.group(1)}"
                parts.append(
                    f"<h2><span class='label'>{label}</span> {html.escape(m.group(2))}</h2>"
                )
            elif line.startswith("- "):
                parts.append(f"<li>{html.escape(line[2:])}</li>")
            elif line.strip():
                parts.append(f"<p>{html.escape(line)}</p>")
    return "\n".join(parts) + "\n</html>\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pack", type=Path, default=None)
    args = parser.parse_args()
    cfg = tomllib.loads((PUBLIC / "sources.toml").read_text(encoding="utf-8"))
    (PUBLIC / "documents").mkdir(parents=True, exist_ok=True)
    (PUBLIC / "raw").mkdir(parents=True, exist_ok=True)
    rows, docs = [], []
    for item in cfg["page"]:
        raw = fetch(item["path"])
        page = json.loads(raw)
        (PUBLIC / "raw" / f"{item['doc_id']}.json").write_bytes(raw)
        md = to_markdown(item["doc_id"], page)
        out = PUBLIC / "documents" / f"{item['doc_id']}_v1.0.md"
        out.write_text(md, encoding="utf-8", newline="\n")
        n_sections = len(re.findall(r"^## \d+\. ", md, flags=re.M))
        rows.append(
            {
                "doc_id": item["doc_id"],
                "title": page["title"].strip(),
                "url": "https://www.gov.uk" + page["base_path"],
                "content_id": page.get("content_id", ""),
                "public_updated_at": page["public_updated_at"],
                "updated_at": page["updated_at"],
                "fetched_utc": dt.datetime.now(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "sha256": hashlib.sha256(raw).hexdigest(),
                "sections": n_sections,
                "words": len(md.split()),
                "licence": cfg["licence"],
            }
        )
        docs.append((item["doc_id"], md))
        print(f"{item['doc_id']} {page['title']}: {n_sections} sections, {len(md.split())} words")
    with open(PUBLIC / "manifest.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    if args.pack:
        args.pack.mkdir(parents=True, exist_ok=True)
        (args.pack / "documents.html").write_text(pack_html(docs), encoding="utf-8")
        print(f"pack written to {args.pack}")


if __name__ == "__main__":
    main()
