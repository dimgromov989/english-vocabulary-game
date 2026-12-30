words_easy = {
    "family": "семья",
    "hand": "рука",
    "people": "люди",
    "evening": "вечер",
    "minute": "минута",
}

words_medium = {
    "believe": "верить",
    "feel": "чувствовать",
    "make": "делать",
    "open": "открывать",
    "think": "думать",
}

words_hard = {
    "rural": "деревенский",
    "fortune": "удача",
    "exercise": "упражнение",
    "suggest": "предлагать",
    "except": "кроме",
}

levels = {
    0: "Нулевой",
    1: "Так себе",
    2: "Можно лучше",
    3: "Норм",
    4: "Хорошо",
    5: "Отлично",
}


def choose_difficulty():
    print("Выберите уровень сложности: легкий, средний, сложный.")
    difficulty = input().lower()
    if difficulty == "легкий":
        return words_easy
    if difficulty == "сложный":
        return words_hard
    return words_medium


def play_game(words):
    answers = {}
    print("Выбран уровень сложности. Мы предложим 5 слов — подберите перевод.")

    for word, translation in list(words.items())[:5]:
        length = len(translation)
        unit = "буквы" if 2 <= length <= 4 else "букв"
        print(f"\n{word}, {length} {unit}, начинается на {translation[0]}...")
        answer = input()
        answers[word] = answer == translation
        feedback = "Верно" if answers[word] else "Неверно"
        print(f"{feedback}. {word} — это {translation}.")

    return answers


def display_results(answers):
    correct_words = []
    incorrect_words = []
    for word, correct in answers.items():
        if correct:
            correct_words.append(word)
        else:
            incorrect_words.append(word)

    print("\nПравильно переведенные слова:\n")
    print("\n".join(correct_words) or "—")
    print("\nОшибки в словах:\n")
    print("\n".join(incorrect_words) or "—")


def calculate_rank(answers):
    correct_count = sum(answers.values())
    rank = levels[correct_count]
    print("\nВаш ранг:")
    print(rank)


if __name__ == "__main__":
    words = choose_difficulty()
    answers = play_game(words)
    display_results(answers)
    calculate_rank(answers)
    print("\nЗавершение программы.")
