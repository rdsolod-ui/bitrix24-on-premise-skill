"""Read-only preflight for a knowledge-base article source. Standard library only."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

LIMIT = 16 * 1024 * 1024
WORD = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
EXTERNAL = re.compile(r"(?:https?://|www\.)", re.I)


def read_member(archive, name):
    info = archive.getinfo(name)
    if info.file_size > LIMIT:
        raise ValueError("XML part exceeds the size limit")
    return ET.fromstring(archive.read(info))


def source_text(path):
    if path.stat().st_size > LIMIT:
        raise ValueError("source exceeds the size limit")
    if path.suffix.lower() in {".md", ".txt"}:
        value = path.read_text("utf-8-sig")
        return value, len(re.findall(r"^#{1,6}\s+\S", value, re.M)), 0
    if path.suffix.lower() != ".docx":
        raise ValueError("expected a DOCX, Markdown or UTF-8 text file")
    with ZipFile(path) as archive:
        doc = read_member(archive, "word/document.xml")
        body = doc.find(WORD + "body")
        if body is None:
            raise ValueError("missing Word document body")
        contents = []
        headings = 0
        for para in body.iter(WORD + "p"):
            style = para.find(f"{WORD}pPr/{WORD}pStyle")
            name = style.get(WORD + "val", "") if style is not None else ""
            value = "".join(node.text or "" for node in para.iter(WORD + "t"))
            # The title is entered in the portal's separate article title field.
            if not contents and name == "Title":
                continue
            headings += int(name.startswith("Heading"))
            if value.strip():
                contents.append(value)
        linked = 0
        for name in archive.namelist():
            if name.startswith("word/_rels/") and name.endswith(".rels"):
                linked += sum(node.get("TargetMode") == "External" for node in read_member(archive, name))
        return "\n".join(contents), headings, linked


def check(path, tags, no_external=False):
    value, headings, links = source_text(path)
    clean_tags = [t.strip() for t in tags if t.strip()]
    issues = []
    normalized = re.sub(r"\s+", "", value)
    if not normalized:
        issues.append("empty article body")
    if not clean_tags:
        issues.append("supply contextual tags for the portal Tags field")
    if len(set(t.casefold() for t in clean_tags)) != len(clean_tags):
        issues.append("duplicate tags")
    written = len(EXTERNAL.findall(value))
    if no_external and (links or written):
        issues.append("external links present")
    return dict(headings=headings, tags=clean_tags, body_chars=len(normalized),
                body_sha256=hashlib.sha256(normalized.encode()).hexdigest(),
                external_relationships=links, written_urls=written, issues=issues)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("--tag", action="append", default=[])
    p.add_argument("--no-external-links", action="store_true")
    a = p.parse_args(argv)
    try:
        report = check(a.source, a.tag, a.no_external_links)
    except (OSError, ValueError, KeyError, BadZipFile, ET.ParseError) as exc:
        print(f"article inspection failed: {type(exc).__name__}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report["issues"]))


if __name__ == "__main__":
    raise SystemExit(main())
