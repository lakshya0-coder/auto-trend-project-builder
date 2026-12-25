import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from main import main
from reel_generator.formatter import render_plain
from reel_generator.generator import generate_reel_ideas


class TestReelGenerator(unittest.TestCase):
    def test_generates_five_ideas_for_known_niche(self) -> None:
        ideas = generate_reel_ideas("Gym")
        self.assertEqual(len(ideas), 5)
        for idx, idea in enumerate(ideas, start=1):
            self.assertEqual(idea.index, idx)
            self.assertTrue(idea.hook.strip())
            self.assertEqual(len(idea.script), 4)
            self.assertTrue(idea.caption.strip())
            self.assertEqual(len(idea.hashtags), 5)
            self.assertEqual(len(set(idea.hashtags)), 5)
            for tag in idea.hashtags:
                self.assertTrue(tag.startswith("#"))

    def test_generates_five_ideas_for_arbitrary_topic(self) -> None:
        ideas = generate_reel_ideas("Pottery")
        self.assertEqual(len(ideas), 5)
        self.assertIn("#pottery", ideas[0].hashtags)

    def test_empty_topic_raises(self) -> None:
        with self.assertRaises(ValueError):
            generate_reel_ideas("   ")

    def test_render_plain_contains_all_sections(self) -> None:
        ideas = generate_reel_ideas("Gym")
        output = render_plain("Gym", ideas)
        self.assertIn("INSTAGRAM REEL IDEAS FOR: GYM", output)
        self.assertIn("Hook (0-3s)", output)
        self.assertIn("Script (30s)", output)
        self.assertIn("Caption", output)
        self.assertIn("Hashtags (5)", output)

    def test_cli_with_argument_and_plain_flag(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            code = main(["Gym", "--plain"])
        self.assertEqual(code, 0)
        out = buf.getvalue()
        self.assertIn("Idea #1:", out)
        self.assertIn("Idea #5:", out)

    def test_cli_interactive_prompt(self) -> None:
        buf = io.StringIO()
        with patch("builtins.input", return_value="Coding"), redirect_stdout(buf):
            code = main(["--plain"])
        self.assertEqual(code, 0)
        self.assertIn("INSTAGRAM REEL IDEAS FOR: CODING", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
