import re
from collections import Counter
from typing import Optional

# ---------- константа ----------
TEXT = "Привет, мир! Мир прекрасен, и мир ждёт."


# ---------- уровень 1 ----------
# разбивает текст на слова, игнорирует знаки препинания, приводит к нижнему регистру
def split_words(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())


# ---------- уровень 2 ----------
# возвращает словарь "слово -> количество вхождений", входной список не меняется
def count_word_frequencies(words: list[str]) -> dict[str, int]:
    return dict(Counter(words))


# ---------- уровень 3 ----------
# возвращает самое частое слово, для пустого словаря возвращает None
def top_word(freq: dict[str, int]) -> Optional[str]:
    if not freq:
        return None
    return max(freq, key=lambda w: freq[w])


# ---------- проверка чистоты ----------
def check_purity(text: str) -> None:
    words = split_words(text)
    words_snapshot = list(words)           # снимок списка до вызова
    freq = count_word_frequencies(words)
    freq_snapshot = dict(freq)             # снимок словаря до вызова
    top_word(freq)

    assert words == words_snapshot         # count_word_frequencies не изменила список
    assert freq == freq_snapshot           # top_word не изменила словарь

    # одинаковый вход -> одинаковый выход (детерминированность)
    assert split_words(text) == split_words(text)
    assert count_word_frequencies(words) == count_word_frequencies(words)
    assert top_word(freq) == top_word(freq)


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