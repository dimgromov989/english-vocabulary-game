import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import main


class GameTests(unittest.TestCase):
    def test_difficulty(self):
        for choice, expected in [
            ("ЛЕГКИЙ", main.words_easy),
            ("средний", main.words_medium),
            ("Сложный", main.words_hard),
            ("", main.words_medium),
            ("неизвестный", main.words_medium),
        ]:
            with self.subTest(choice=choice), patch("builtins.input", return_value=choice):
                with redirect_stdout(StringIO()):
                    self.assertEqual(main.choose_difficulty(), expected)

    def test_all_words_and_hints(self):
        for words in (main.words_easy, main.words_medium, main.words_hard):
            self.assertEqual(len(words), 5)
            output = StringIO()
            with patch("builtins.input", side_effect=words.values()), redirect_stdout(output):
                answers = main.play_game(words)
            self.assertEqual(answers, dict.fromkeys(words, True))
            for word, translation in words.items():
                self.assertIn(f"{word}, {len(translation)} букв", output.getvalue())
                self.assertIn(f"начинается на {translation[0]}...", output.getvalue())
                self.assertIn(f"Верно. {word} — это {translation}.", output.getvalue())

    def test_five_questions_and_case_sensitive_answers(self):
        words = {**main.words_easy, "extra": "лишний"}
        replies = ["Семья", "рука", "", "вечер", "минута"]
        output = StringIO()
        with patch("builtins.input", side_effect=replies), redirect_stdout(output):
            answers = main.play_game(words)
        self.assertEqual(answers, {
            "family": False, "hand": True, "people": False,
            "evening": True, "minute": True,
        })
        self.assertIn("Неверно. family — это семья.", output.getvalue())
        self.assertNotIn("extra", output.getvalue())

    def test_summary(self):
        with redirect_stdout(StringIO()) as output:
            main.display_results({"family": True, "hand": False, "minute": True})
        self.assertEqual(output.getvalue().split(), [
            "Правильно", "переведенные", "слова:", "family", "minute",
            "Ошибки", "в", "словах:", "hand",
        ])

    def test_every_rank(self):
        ranks = ["Нулевой", "Так себе", "Можно лучше", "Норм", "Хорошо", "Отлично"]
        for score, rank in enumerate(ranks):
            answers = {word: i < score for i, word in enumerate(main.words_easy)}
            with self.subTest(score=score), redirect_stdout(StringIO()) as output:
                main.calculate_rank(answers)
                self.assertEqual(output.getvalue().strip(), f"Ваш ранг:\n{rank}")


if __name__ == "__main__":
    unittest.main()
