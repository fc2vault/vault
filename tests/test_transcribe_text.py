"""transcribe.py: clean-up of the translator's answers (2026-12 subtitle review) — speaker tags
echoed back, dialogue mistaken for a refusal, lower-case batches, a batch that slid by a line, and
Japanese cues that hold two speakers' turns."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import helpers

T = helpers.load("webui/tools/transcribe.py", "transcribe_text_under_test")


class TagEchoTest(unittest.TestCase):
    def test_bracketed_and_bare_tags_are_stripped(self):
        for raw in ("[F] Yeah", "F: Yeah", "M, Yeah", " M: Yeah"):
            self.assertEqual(T._TAG_ECHO.sub("", raw), "Yeah", raw)

    def test_words_that_start_with_the_letters_stay(self):
        for raw in ("Mm, yes", "Fine: ok", "Wow, ok", "M&M's"):
            self.assertEqual(T._TAG_ECHO.sub("", raw), raw)

    def test_parse_strips_the_echo(self):
        self.assertEqual(T.Translator._parse("1: F: So wet\n2: [M] Show me", 2), {1: "So wet", 2: "Show me"})


class RefusalTest(unittest.TestCase):
    def test_dialogue_is_not_a_refusal(self):
        for line in ("I can't do that", "I can't do that anymore", "I can't take it"):
            self.assertIsNone(T.REFUSAL_RE.search(line), line)

    def test_assistant_refusals_still_are(self):
        for line in ("I'm sorry, but I can't help with that.", "I can't translate this content.",
                     "As an AI, I won't"):
            self.assertIsNotNone(T.REFUSAL_RE.search(line), line)


class TidyTest(unittest.TestCase):
    def test_lower_case_lines_get_a_capital_and_I(self):
        self.assertEqual(T.tidy_en("i don't know"), "I don't know")
        self.assertEqual(T.tidy_en("can i take a photo?"), "Can I take a photo?")
        self.assertEqual(T.tidy_en("\"oh, i'm wet\""), "\"Oh, I'm wet\"")
        self.assertEqual(T.tidy_en("…yeah"), "…Yeah")

    def test_mixed_case_words_and_finished_lines_stay(self):
        for line in ("iPhone is fine", "eBay", "I see", "Hm?"):
            self.assertEqual(T.tidy_en(line), line)


class SlidTest(unittest.TestCase):
    def test_same_english_for_different_japanese_is_a_slide(self):
        res = {0: "Okay", 1: "I didn't seem like it, but I was excited",
               2: "I didn't seem like it, but I was excited"}
        self.assertTrue(T.slid([0, 1, 2], res, ["うん", "私の方がノリノリだった", "そうは見えないのに"]))

    def test_a_real_repeat_is_not(self):
        res = {0: "Ah, feels so good", 1: "Ah, feels so good"}
        self.assertFalse(T.slid([0, 1], res, ["あー気持ちいい", "あー気持ちいい"]))
        self.assertFalse(T.slid([0, 1], res, ["見えそう", "見えそうだな"]))


class SplitTurnsTest(unittest.TestCase):
    def test_two_pieces_become_two_cues_sharing_the_time(self):
        out = T.split_turns([[129.0, 138.0, "それ見てどう思いました自分の動画 うーんなんか最初は不思議な感じだったけど"]])
        self.assertEqual([c[2] for c in out], ["それ見てどう思いました自分の動画", "うーんなんか最初は不思議な感じだったけど"])
        self.assertEqual(out[0][0], 129.0)
        self.assertEqual(out[0][1], out[1][0])
        self.assertEqual(out[1][1], 138.0)
        self.assertAlmostEqual(out[0][1], 133.0, delta=0.5)      # 16 of 36 characters

    def test_plain_cues_and_one_character_pieces_stay(self):
        cues = [[1.0, 2.0, "そうですね"], [3.0, 4.0, "あ ん"]]
        self.assertEqual(T.split_turns(cues), cues)


if __name__ == "__main__":
    unittest.main()
