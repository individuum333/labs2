import re
from collections import Counter
from copy import deepcopy
from typing import Callable, Optional

# ---------- константа ----------
TEXT = "Привет, мир! Мир прекрасен, и мир ждёт."


# ---------- уровень 1 ----------
# разбивает текст на слова и приводит к нижнему регистру
def split_words(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())


# ---------- уровень 2 ----------
# возвращает словарь "слово -> количество вхождений"
def count_word_frequencies(words: list[str]) -> dict[str, int]:
    return dict(Counter(words))


# ---------- уровень 3 ----------
# возвращает самое частое слово, для пустого none
def top_word(freq: dict[str, int]) -> Optional[str]:
    if not freq:
        return None
    return max(freq, key=lambda w: freq[w])


# ---------- вспомогательные функции для проверки чистоты ----------
# вызывает func с аргументом arg (результат не нужен) и возвращает arg
def call_and_return_arg(func: Callable, arg):
    func(arg)
    return arg


# True, если func не изменила arg: копия до вызова равна arg после вызова
def stays_unchanged(func: Callable, arg) -> bool:
    return deepcopy(arg) == call_and_return_arg(func, arg)


# ---------- проверка чистоты ----------
def check_purity(text: str) -> None:
    # функции не меняют свои входные данные
    assert stays_unchanged(count_word_frequencies, split_words(text))
    assert stays_unchanged(top_word, count_word_frequencies(split_words(text)))

    # одинаковый вход -> одинаковый выход
    assert split_words(text) == split_words(text)
    assert count_word_frequencies(split_words(text)) == count_word_frequencies(split_words(text))
    assert top_word(count_word_frequencies(split_words(text))) == top_word(count_word_frequencies(split_words(text)))


# ---------- main ----------
def main() -> None:
    print("Слова:", split_words(TEXT))
    print("Частоты:", count_word_frequencies(split_words(TEXT)))
    print("Самое частое слово:", top_word(count_word_frequencies(split_words(TEXT))))

    assert split_words("") == []                 # пустая строка
    assert split_words("!!! ,,, ...") == []      # только знаки препинания

    assert count_word_frequencies([]) == {}      # пустой список

    assert top_word({}) is None                  # пустой словарь

    # вся цепочка
    assert top_word(count_word_frequencies(split_words(TEXT))) == "мир"
    assert top_word(count_word_frequencies(split_words(""))) is None

    check_purity(TEXT)

    print("Все тесты пройдены ✅")


if __name__ == "__main__":
    main()