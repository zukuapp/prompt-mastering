"""Exercise card composition, search and command-line behavior without a model."""
from pathlib import Path
import subprocess
import sys
from unittest import TestCase, main
import unicodedata

import prompt


def cli(*words):
    return subprocess.run([sys.executable, "-IBS", str(Path(prompt.__file__)), *words],
                          text=True, encoding="utf-8", capture_output=True, timeout=10)


class WorkbookTests(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book = prompt.data()

    def test_all_cards_with_and_without_skill(self):
        for slug, row in self.book["cards"].items():
            topic = self.book["topics"][row["topic"]]
            parts = prompt.assemble(self.book, slug)
            self.assertTrue(parts.startswith(row["prompt"] + "\n"))
            self.assertIn(topic["check"], parts)
            self.assertEqual(prompt.assemble(self.book, slug, skill=True), "$zuku-" + slug + " " + parts)

    def test_every_lesson_readable(self):
        for slug, label, text, _ in prompt.lessons():
            self.assertEqual(cli("read", slug).stdout.strip(), text.strip())
            self.assertIn(label, prompt.FOLDERS.values())

    def test_flags(self):
        sample = cli("make", "play-measure-jumps", "--goal", "도약", "--context", "짧음", "--limit",
                     "속도 유지", "--check", "모서리 착지", "--skill")
        self.assertEqual(sample.returncode, 0)
        self.assertIn("$zuku-play-measure-jumps 도약", sample.stdout)
        self.assertIn("짧음", sample.stdout)
        self.assertIn("속도 유지", sample.stdout)
        self.assertIn("모서리 착지", sample.stdout)
        self.assertNotIn("도토리", sample.stdout)

    def test_follow_up(self):
        result = cli("next", "play-measure-jumps")
        self.assertEqual(result.stdout.strip(), self.book["topics"]["play"]["followup"])

    def test_all_words_and_korean_normalization(self):
        found = list(prompt.search(self.book, ["점프", "MEASURE"]))
        self.assertTrue(any("play-measure-jumps" in row for row in found))
        self.assertEqual(found, list(prompt.search(self.book, [unicodedata.normalize("NFD", "점프"), "measure"])))
        self.assertFalse(list(prompt.search(self.book, ["점프", "unknown-topic-9999"])))

    def test_topic(self):
        result = cli("find", "--topic", "block")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(len(result.stdout.splitlines()), 26)
        self.assertTrue(all("[block]" in r for r in result.stdout.splitlines()))

    def test_no_file_or_command_evaluation(self):
        text = "문자 그대로 {goal} $(echo DEMO) <tag> & 3 > 2"
        self.assertEqual(cli("make", "rpg", "--goal", text).stdout.splitlines()[0], text)
        for arg in ["../README.md", "unknown-id", "cards.json"]:
            self.assertNotEqual(cli("read", arg).returncode, 0)
            self.assertNotEqual(cli("make", arg).returncode, 0)

    def test_reject_ambiguous_or_long_inputs(self):
        for invalid in [" ", "줄1\n줄2", "\x1b[31m", "\u202ehello", "가" * 601]:
            self.assertRaises(ValueError, prompt.assemble, self.book, "rpg", invalid)
        self.assertEqual(len(prompt.clean("가" * 600)), 600)


if __name__ == "__main__":
    main()
