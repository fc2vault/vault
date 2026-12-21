"""The translator's word library (tools/subs_glossary.py) and how transcribe.py uses it: notes next to
the lines they belong to, and a second look at a line that shows a known mistake."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import helpers

T = helpers.load("webui/tools/transcribe.py", "transcribe_words_under_test")
G = T.words


class NotesTest(unittest.TestCase):
    def test_only_the_words_in_the_line(self):
        self.assertEqual(G.notes_for("今日は天気がいいですね"), [])
        self.assertIn("ゴム = condom", G.notes_for("ゴムつけて"))

    def test_sex_words_need_a_sex_scene(self):
        self.assertEqual(G.notes_for("もう行く"), [])
        self.assertTrue(any("cum" in n for n in G.notes_for("もう行く", sex=True)))

    def test_words_inside_other_words_are_left_alone(self):
        for ja in ("学生です", "ワンピース可愛い", "カップル多いね"):
            self.assertFalse([n for n in G.notes_for(ja, sex=True) if n.startswith(("生", "ピース", "カップ"))], ja)


class ProblemsTest(unittest.TestCase):
    def test_known_mistakes_are_found(self):
        for ja, en, sex, voice in (
                ("外出すから", "Because I'm going outside", False, ""),
                ("嘘?", "Lie?", False, ""),
                ("パンツ見せて", "Show me your pants", False, ""),
                ("生で入れて", "Insert it naked", True, ""),
                ("来た", "I came", False, ""),
                ("違います", "Different", False, ""),
                ("経験人数は?", "What's your experience count?", False, ""),
                ("一人でするの好き?", "Do I like doing it alone?", False, "M"),
                ("いらないでしょ?", "I don't need them.", False, "")):
            self.assertTrue(G.problems(ja, en, sex, voice), (ja, en))

    def test_good_lines_pass(self):
        for ja, en, sex, voice in (
                ("外出すから", "I'll pull out.", False, ""),
                ("嘘?", "No way, really?", False, ""),
                ("パンツ見せて", "Show me your panties", False, ""),
                ("生で入れて", "Put it in raw", True, ""),
                ("僕も脱いでいいですか?", "Can I take mine off too?", False, "M"),
                ("どうしたの?", "What's wrong?", False, "")):
            self.assertEqual(G.problems(ja, en, sex, voice), [], (ja, en))


class SceneTest(unittest.TestCase):
    def test_interview_and_sex_are_told_apart(self):
        talk = ["今日はよろしくお願いします", "お仕事は何してるの?", "カフェです", "へえ、いいね"] * 6
        sex = ["気持ちいい?", "もっと奥", "イっちゃう", "すごい濡れてる"] * 6
        flags = G.sex_scene(talk + sex)
        self.assertFalse(any(flags[:10]))
        self.assertTrue(all(flags[-10:]))


class NoiseTest(unittest.TestCase):
    def test_recogniser_noise(self):
        for ja in ("あなたはあなたのためにできなかった。", "me", "眠れ\ufffdながら"):
            self.assertTrue(G.is_noise(ja), ja)
        for ja in ("あなたが好き", "はい", "お腹すいた", "OKです"):
            self.assertFalse(G.is_noise(ja), ja)


class KansaiTest(unittest.TestCase):
    def test_dialect_film(self):
        self.assertTrue(G.is_kansai(["元気そうやん", "ほんまに?", "知らんねん", "わからへん"] * 3))
        self.assertFalse(G.is_kansai(["行っちゃう?", "やろうか", "この辺へんだよ", "そんなにね"] * 10))


class FakeTranslator(T.Translator):
    def __init__(self, answers):
        self.answers, self.prompts, self.system = list(answers), [], T.LLM_SYSTEM

    def chat(self, user, max_tokens):
        self.prompts.append(user)
        return self.answers.pop(0)


class SecondLookTest(unittest.TestCase):
    def test_a_known_mistake_is_asked_again(self):
        tr = FakeTranslator(["1: Lie?\n2: It's hot today.", "1: No way, really?"])
        out, refused = tr.translate(["嘘?", "今日は暑いね"])
        self.assertEqual(out, ["No way, really?", "It's hot today."])
        self.assertEqual(len(tr.prompts), 2)
        self.assertIn("嘘? = no way, really?", tr.prompts[0])
        self.assertEqual((tr.looked, tr.mended), (1, 1))

    def test_a_second_answer_that_is_no_better_is_not_taken(self):
        tr = FakeTranslator(["1: Was that a lie?", "1: A lie?"])
        self.assertEqual(tr.translate(["え、嘘?本当に?"])[0], ["Was that a lie?"])
        self.assertEqual((tr.looked, tr.mended), (1, 0))

    def test_a_line_with_one_meaning_has_a_last_resort(self):
        tr = FakeTranslator(["1: Worst case", "1: Worst-case"])
        self.assertEqual(tr.translate(["最悪"])[0], ["That's awful."])

    def test_a_single_wrong_word_is_swapped_without_asking(self):
        tr = FakeTranslator(["1: Those pants are cute\n2: Your style is great"])
        out, _ = tr.translate(["可愛いパンツだね", "スタイルいいね"])
        self.assertEqual(out, ["Those panties are cute", "Your figure is great"])
        self.assertEqual(len(tr.prompts), 1)

    def test_good_lines_are_not_asked_again(self):
        tr = FakeTranslator(["1: It's hot today."])
        tr.translate(["今日は暑いね"])
        self.assertEqual(len(tr.prompts), 1)
        self.assertNotIn("Word notes", tr.prompts[0])


class UnquoteTest(unittest.TestCase):
    def test_only_quotes_around_the_whole_answer_go(self):
        self.assertEqual(T.unquote('"Yes."'), "Yes.")
        self.assertEqual(T.unquote('Say "I\'m eating"'), 'Say "I\'m eating"')
        self.assertEqual(T.unquote('"Yes'), "Yes")
        self.assertEqual(T.unquote('"Yes," he said, "now"'), '"Yes," he said, "now"')


class ReviewedRulesTest(unittest.TestCase):
    """Rules that once made right lines wrong, and mishearings that come back."""

    def test_right_lines_are_not_flagged(self):
        for ja, en, sex, voice in (
                ("鼻水出る", "My nose is running", True, "F"),
                ("力入ってる", "You're tensing up", True, ""),
                ("キレイにして", "Clean it up", True, ""),
                ("違う?", "Is that wrong?", True, "")):
            self.assertEqual(G.problems(ja, en, sex, voice), [], ja)

    def test_misheard_words_are_known(self):
        for ja, en in (("テンマ使っていい?", "Can I use the tenma?"),
                       ("しくべ気持ちいい", "It feels good"),
                       ("乳輪", "Milk ring")):
            self.assertTrue(G.problems(ja, en, True), ja)

    def test_foreign_scraps_are_noise(self):
        self.assertTrue(G.is_noise("감사합니다"))
        self.assertFalse(G.is_noise("四つん這いになって"))


@unittest.skipUnless(shutil.which("ffmpeg"), "needs ffmpeg")
class SoundHoleTest(unittest.TestCase):
    def test_a_hole_in_the_sound_becomes_silence(self):
        with tempfile.TemporaryDirectory() as d:
            src = os.path.join(d, "hole.mkv")
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "lavfi", "-i", "sine=duration=4",
                            "-af", "asetpts=PTS+gte(T\\,2)*6/TB", "-c:a", "aac", src], check=True)
            wav = T.take_sound(src, d, 10)
            with wave.open(wav) as w:
                self.assertAlmostEqual(w.getnframes() / w.getframerate(), 10, delta=0.5)


if __name__ == "__main__":
    unittest.main()
