#!/usr/bin/env python3
"""Search or assemble a prompt locally. No model, network or account needed."""
import argparse
import json
from pathlib import Path
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent
FOLDERS = {"games": "게임 한 판", "writing": "일상과 글쓰기", "engineering": "게임 개발 실험", "tools": "에이전트와 제작 도구"}
LIMIT = 600


def data():
    return json.loads((ROOT / "cards.json").read_text(encoding="utf-8"))


def lessons():
    for area, label in FOLDERS.items():
        for p in sorted((ROOT / "lessons" / area).glob("*.md")):
            if p.is_symlink() or p.resolve() != p:
                raise ValueError("Linked lessons are not supported")
            text = p.read_text(encoding="utf-8")
            yield p.stem, label, text, p.relative_to(ROOT).as_posix()


def clean(s):
    if s is None:
        return None
    s = unicodedata.normalize("NFC", s.strip())
    if not 1 <= len(s) <= LIMIT or any(unicodedata.category(c) in ("Cc", "Cf", "Cs", "Zl", "Zp") for c in s):
        raise ValueError("Use a single line of 1–600 visible characters")
    return s


def assemble(book, slug, goal=None, context=None, limit=None, check=None, skill=False):
    row = book["cards"].get(slug)
    if not row:
        raise ValueError("Unknown card. Try find.")
    topic = book["topics"][row["topic"]]
    first = clean(goal) or row["prompt"]
    parts = [("$zuku-" + slug + " " if skill else "") + first]
    if context is not None:
        parts.append("현재 관찰한 내용\n" + clean(context))
    if limit is not None:
        parts.append("지켜야 할 조건\n" + clean(limit))
    parts.append("완료 기준\n" + (clean(check) or topic["check"]))
    parts.append("확인한 결과와 아직 확인하지 못한 항목을 나눠 줘. 파일 삭제, 결제나 외부 공개 전에 멈추고 내 확인을 받아 줘.")
    return "\n\n".join(parts)


def search(book, query, topic=None):
    words = unicodedata.normalize("NFC", " ".join(query)).casefold().split()
    def matches(text):
        text = unicodedata.normalize("NFC", text).casefold()
        return all(word in text for word in words)
    if topic is None:
        for slug, label, body, path in lessons():
            if matches(" ".join((slug, label, body))):
                yield f"lesson  {slug}  {body.splitlines()[0][2:]}"
    for slug, row in book["cards"].items():
        cat = row["topic"]
        t = book["topics"][cat]
        if (not topic or topic == cat) and matches(" ".join([slug, cat, t["ko"], t["en"], row["title"], row["prompt"]])):
            yield f"card    {slug}  [{cat}] {row['title']}"


def main():
    book = data()
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="op", required=True)
    sub.add_parser("topics", help="List the prompt categories")
    find = sub.add_parser("find", help="Find lessons and cards by all search words")
    find.add_argument("query", nargs="*")
    find.add_argument("--topic", choices=list(book["topics"]))
    read = sub.add_parser("read", help="Print a lesson or example")
    read.add_argument("slug")
    follow = sub.add_parser("next", help="Get a follow-up prompt for a card")
    follow.add_argument("slug")
    make = sub.add_parser("make", help="Customize one example and its acceptance test")
    make.add_argument("slug")
    for key in ["goal", "context", "limit", "check"]:
        make.add_argument("--" + key)
    make.add_argument("--skill", action="store_true", help="Include an installed ZUKU skill name")
    options = parser.parse_args()
    if options.op == "topics":
        for key, t in book["topics"].items():
            print(f"{key:12} {t['ko']} · {t['en']}")
    elif options.op == "find":
        hits = list(search(book, options.query, options.topic))
        if not hits:
            parser.error("No matches. Try fewer words or topics.")
        print("\n".join(hits))
    elif options.op == "make":
        print(assemble(book, options.slug, options.goal, options.context, options.limit, options.check, options.skill))
    elif options.slug in book["cards"]:
        row = book["cards"][options.slug]
        if options.op == "next":
            print(book["topics"][row["topic"]]["followup"])
        else:
            print(row["prompt"])
    else:
        for slug, _, body, _ in lessons():
            if options.op == "read" and slug == options.slug:
                print(body.rstrip())
                return
        parser.error("Unknown example. Try find.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError) as exc:
        sys.exit(str(exc))
