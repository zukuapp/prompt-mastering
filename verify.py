"""Reproduce the handbook from its topics, cards and lessons. Run locally."""
import json
import re
import sys

import prompt

ROOT = prompt.ROOT
FENCES = re.compile(r"^```([a-z]+)\n(.*?)^```$", re.M | re.S)


def require(test, what):
    if not test:
        raise ValueError(what)


def metadata(book):
    require(book["source"] == "https://github.com/zukuapp/zuku-agent-skills/blob/v27.26122801/skills/",
            "Check the source release")
    require(len(book["topics"]) == 22 and len(book["cards"]) == 379, "Unexpected inventory")
    ids = set()
    examples = set()
    for slug, card in book["cards"].items():
        require(re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", slug), slug)
        require(card["topic"] in book["topics"], slug)
        require(card["prompt"] not in examples, slug)
        require(card["title"] and prompt.clean(card["prompt"]) == card["prompt"], slug)
        examples.add(card["prompt"])
        require(card["prompt"] in prompt.assemble(book, slug), slug)
        ids.add(slug)
    intro = ["# 실습 27편", "", "[시작하기](README.md) · [짧은 요청 379개](cards/index.md)", "",
             "원하는 한 편을 열고 첫 요청만 먼저 보내세요. 결과를 확인한 다음 후속 요청을 골라 쓰세요.", ""]
    seen = set()
    for slug, family, body, path in prompt.lessons():
        require(body.startswith("# ") and slug not in ids and slug not in seen, slug)
        seen.add(slug)
        blocks = FENCES.findall(body)
        require(body.count("```") == 2 * len(blocks), slug + " fences")
        require(len([s for lang, s in blocks if lang == "text" and len(s.strip()) >= 15]) >= 2, slug)
        for lang, text in blocks:
            if lang == "json":
                json.loads(text)
        if family not in intro:
            intro += [family, ""]
        intro.append("- [" + body.splitlines()[0][2:] + "](" + path + ")")
    require(len(seen) == 27, "Missing workshop")
    for family in prompt.FOLDERS.values():
        i = intro.index(family)
        intro[i] = "## " + family
        intro.insert(i, "")
    yield "lessons.md", "\n".join(intro).replace("\n\n\n", "\n\n") + "\n"
    index = ["# 바로 써 볼 게임 제작 요청 379개", "",
             "[처음으로](../README.md) · [실습 27편](../lessons.md) · [좋은 요청을 판단하는 법](../guide.md)", "",
             "각 제목 아래 첫 요청을 복사하세요. 실제 작업 자료는 공개해도 되는 작은 예시로 바꿔 넣으세요. "
             "각 페이지 첫머리에 결과를 확인할 질문과 다시 요청하는 문장이 있습니다.", "",
             "| 주제 | 분야 | 예시 |", "| --- | --- | ---: |"]
    for topic, meta in book["topics"].items():
        require(re.fullmatch("[a-z]+", topic), "Topic name")
        selected = [(name, c) for name, c in book["cards"].items() if c["topic"] == topic]
        require(selected, "Empty topic " + topic)
        index.append(f"| [{meta['ko']}]({topic}.md) | {meta['en']} | {len(selected)} |")
        body = ["# " + meta["ko"], "", "[다른 주제](index.md) · [실습](../lessons.md)", "",
                "**결과를 보고 확인하세요.** " + meta["check"], "",
                "결과가 아쉬울 때 이어서 보낼 요청", "", "```text", meta["followup"], "```", ""]
        for slug, card in selected:
            url = book["source"] + "zuku-" + slug + "/SKILL.md"
            body += ["## " + card["title"], "", "```text", card["prompt"], "```", "",
                     "[제작 절차와 검증 방법](" + url + ") · `" + slug + "`", ""]
        yield "cards/" + topic + ".md", "\n".join(body)
    yield "cards/index.md", "\n".join(index) + "\n"


def main(refresh):
    docs = dict(metadata(prompt.data()))
    for path, text in docs.items():
        dest = ROOT / path
        if refresh:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8", newline="\n")
        require(dest.read_bytes() == text.encode("utf-8"), "Out of date: " + path)
    for p in ROOT.rglob("*.md"):
        if ".git" in p.parts:
            continue
        body = p.read_text(encoding="utf-8")
        require(body.count("```") % 2 == 0, p.name + " incomplete example")
        for target in re.findall(r"\]\(([^\s)]+)\)", body):
            if target.startswith(("https://", "#")):
                continue
            local = (p.parent / target.split("#")[0]).resolve()
            require(local.is_relative_to(ROOT) and local.is_file(), "Missing link " + target)
    print("PASS 379 prompts, 22 topics, 27 workshops, JSON examples, indexes and local links")


if __name__ == "__main__":
    require(sys.argv[1:] in ([], ["--refresh"]), "Use verify.py [--refresh]")
    main("--refresh" in sys.argv)
