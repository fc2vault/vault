"""transcribe.py with Apple's recogniser: cutting its long stretches at pauses, sentence ends and
changes of voice, what is left for Whisper, and which listener the settings pick."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import helpers

T = helpers.load("webui/tools/transcribe.py", "transcribe_apple_under_test")
S = helpers.load("webui/subtitles.py", "subtitles_apple_under_test")


def chars(text, t=0.0, step=0.1, pauses=None):
    """One entry per character; pauses {index: seconds} sit inside the character after them."""
    out = []
    for i, c in enumerate(text):
        d = step + (pauses or {}).get(i, 0.0)
        out.append([round(t, 3), round(t + d, 3), c, 0.9])
        t += d
    return out


class CutTest(unittest.TestCase):
    def test_sentence_end_and_pause(self):
        p = T.apple_pieces(chars("寒いね。行こうかはい", pauses={8: 2.0}))
        self.assertEqual([x[2] for x in p], ["寒いね。", "行こうか", "はい"])
        # the pause is counted into は: the line starts when it is spoken, not when the silence begins
        self.assertGreater(p[2][0], p[1][1] + 1.5)

    def test_short_pause_is_joined_again_unless_the_voice_changes(self):
        p = T.apple_pieces(chars("今日はさ寒いね", pauses={4: 0.8}))
        self.assertEqual(len(p), 2)
        self.assertEqual([x[2] for x in T.apple_join(p, ["M", "M"])], ["今日はさ寒いね"])
        self.assertEqual([x[2] for x in T.apple_join(p, ["M", "F"])], ["今日はさ", "寒いね"])

    def test_unsure_lines_go(self):
        p = [[0, 1, "そうだね", 0.2, True, []], [2, 3, "寒いね", 0.9, True, []]]
        self.assertEqual([x[2] for x in T.apple_join(p, ["", ""])], ["寒いね"])

    def test_voice_runs(self):
        self.assertEqual("".join(T.voice_runs([-9] * 5 + [9] * 5)), "MMMMMFFFFF")
        self.assertEqual("".join(T.voice_runs([-9] * 5 + [9] + [-9] * 5)), "M" * 11)     # a blip
        self.assertEqual(T.voice_runs([0, 0]), ["", ""])

    def test_turns_end_where_a_phrase_can(self):
        for a, b in (("寒くない", "寒いね"), ("この間のセックス。", "うん"), ("いいですか", "はい")):
            self.assertTrue(T.TURN_END.search(a) and T.TURN_START.search(b), (a, b))
        for a, b in (("彼", "氏とは"), ("どうい", "うところ"), ("おしまいです", "か"), ("できるん", "だろう")):
            self.assertFalse(T.TURN_END.search(a) and T.TURN_START.search(b), (a, b))


class GapTest(unittest.TestCase):
    def test_without(self):
        s = T.SR
        self.assertEqual(T.without([(0, 10 * s)], [(2 * s, 5 * s)]), [(0, 2 * s), (5 * s, 10 * s)])
        self.assertEqual(T.without([(0, 10 * s)], [(int(.3 * s), int(9.7 * s))]), [])     # scraps
        self.assertEqual(T.without([(0, s)], []), [(0, s)])


class TwoHearingsTest(unittest.TestCase):
    def test_lines_and_second_hearing(self):
        apple = [p for c in (chars("両手を目指して", 10.0), chars("寒いね", 30.0), chars("はい", 50.0))
                 for p in T.apple_pieces(c)]
        lines = [p[:3] for p in apple] + [[40.0, 40.5, "さん"]]
        whisper = [[10.0, 11.0, "行手を目指して"], [20.0, 22.0, "お腹が空いたら"], [24.0, 26.0, "お腹が空いたら"],
                   [50.0, 50.3, "はい"], [60.0, 61.0, "大丈夫ですか"]]
        cues, heard = T.two_hearings(whisper, apple, lines)
        self.assertEqual([c[2] for c in cues], ["行手を目指して", "寒いね", "はい", "大丈夫ですか"])
        self.assertEqual(heard, ["両手を目指して", "", "", ""])

    def test_the_translator_sees_both(self):
        seen = []

        class Fake(T.Translator):
            def __init__(self):
                pass

            def chat(self, user, max_tokens):
                seen.append((self.system, user))
                return "1: Aiming for both hands"
        self.assertEqual(Fake().translate(["行手"], heard=["両手"])[0], ["Aiming for both hands"])
        self.assertIn("{heard: 両手}", seen[0][1])
        self.assertIn(T.HEARD_NOTE, seen[0][0])


class OptionsTest(unittest.TestCase):
    can = {"llm": ["mlx"], "apple": "installed"}

    def test_listener(self):
        self.assertEqual(S.options({"listener": "apple"}, self.can)["listener"], "apple")
        self.assertEqual(S.options({"listener": "both"}, self.can)["listener"], "both")
        self.assertEqual(S.options({"listener": "both"}, {"llm": ["mlx"]})["listener"], "whisper")
        self.assertEqual(S.options({}, self.can)["listener"], "whisper")
        self.assertEqual(S.options({"listener": "apple"}, {"llm": ["mlx"], "apple": ""})["listener"], "whisper")
        self.assertEqual(S.options({"listener": "apple", "whisper_translator": "whisper"}, self.can)["listener"], "whisper")

    def test_turbo_only_with_the_two_step_translator(self):
        turbo = {"whisper_model": "large-v3-turbo"}
        self.assertIn("large-v3-turbo", S.MODELS)
        self.assertIn("large-v3-turbo", T.MLX_REPOS)
        self.assertEqual(S.options(turbo, self.can)["model"], "large-v3-turbo")
        self.assertEqual(S.options(dict(turbo, whisper_translator="whisper"), self.can)["model"], "large-v3")


if __name__ == "__main__":
    unittest.main()
