"""transcribe.py text filters: Whisper loops, stray foreign words, stock hallucinations, moans."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import helpers

T = helpers.load("webui/tools/transcribe.py", "transcribe_under_test")


class FilterTest(unittest.TestCase):
    def test_loop(self):
        self.assertTrue(T.is_loop("あ" * 60))
        self.assertTrue(T.is_loop("あ、" * 20))
        self.assertTrue(T.is_loop("ああ!" * 8))
        for real in ("子宮の中出して、赤ちゃん欲しい", "気持ちいい気持ちいい", "ちょうだい!ちょうだい!たくさん!"):
            self.assertFalse(T.is_loop(real), real)

    def test_foreign_words(self):
        self.assertEqual(T.drop_foreign("僕が coaster"), "僕が")
        self.assertEqual(T.drop_foreign("片手はマシ influential"), "片手はマシ")
        for keep in ("SRサイズ", "OKです", "Tバック", "AVとか"):
            self.assertEqual(T.drop_foreign(keep), keep)

    def test_stock_lines(self):
        self.assertFalse(T.keep("私はあなたを愛しています", 0, 0))
        self.assertFalse(T.keep("後ろの位置をご覧ください", 0, 0))
        self.assertTrue(T.keep("愛してる", 0, 0))

    def test_model_chatter_is_not_a_subtitle(self):
        for bad in ("Please provide the Japanese subtitle lines you would like me to translate.",
                    '[Note: Likely misheard "Live broadcast"]', "Since [Name] appeared.", "I know all about you, [M]."):
            self.assertTrue(T.REFUSAL_RE.search(bad), bad)
        for real in ("Please give it to me", "Take note of this", "I can't say that", "Do you speak Japanese?"):
            self.assertFalse(T.REFUSAL_RE.search(real), real)
        self.assertEqual(T.tidy_en("I've been [rubbing] it"), "I've been rubbing it")
        self.assertEqual(T.Translator._parse("1: [m] Everyone is beautiful", 1), {1: "Everyone is beautiful"})

    def test_countdown_is_copied(self):
        for n in ("1", "3.2,0,0", "3-1", "3、2、1"):
            self.assertTrue(T.ONLY_NUMBER.fullmatch(n), n)
        for t in ("21歳?", "3回", "...", "2P"):
            self.assertFalse(T.ONLY_NUMBER.fullmatch(t), t)

        class Fake(T.Translator):
            def __init__(self):
                pass

            def chat(self, user, max_tokens):
                return "1: Please provide the Japanese text.\n2: Hello"
        self.assertEqual(Fake().translate(["3、2、1", "こんにちは"])[0], ["3,2,1", "Hello"])

    def test_read_srt_keeps_number_lines(self):
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "x.srt")
            T.write_srt(p, [[1.0, 2.0, "3"], [2.0, 3.0, "Hello"]])
            self.assertEqual([c[2] for c in T.read_srt(p)], ["3", "Hello"])

    def test_glossary_has_the_reviewed_fixes(self):
        for w in ("射精", "ゴム", "ムラムラ", "電マ", "パンツ = panties"):
            self.assertTrue(w in T.LLM_SYSTEM or any(r[0].search(w) or w in r[1] for r in T.words.RULES), w)
        self.assertTrue(T.words.problems("この子可愛い", "This kid is cute"))
        self.assertFalse(T.words.problems("子供いるの?", "Do you have kids?"))


if __name__ == "__main__":
    unittest.main()
