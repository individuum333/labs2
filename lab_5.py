# Задача 5
from functools import reduce, partial
# Дано: 
students = [
{"name": "Анна", "age": 20, "grade": 4.5},
{"name": "Борис", "age": 22, "grade": 3.8},
{"name": "Виктор", "age": 19, "grade": 4.2},
{"name": "Галина", "age": 21, "grade": 4.9},
{"name": "Дмитрий", "age": 23, "grade": 3.5},
]

MIN_GRADE = 4.0

# Уровень 1 (10 минут):**
# Используя `map`, создайте список строк вида `"Имя: {name}, Оценка: {grade}"`.

by_min_grade = lambda threshold: lambda student: student["grade"] > threshold
filter_top_students = partial(filter, by_min_grade(MIN_GRADE))

print(
    "Уровень 1:",
    list(map(
        lambda s: f"Имя: {s['name']}, Оценка: {s['grade']}",
        students
    ))
)



# Уровень 2 (10 минут):**
# Используя `filter`, отберите студентов с оценкой выше 4.0.

print("Уровень 2 (итератор):", filter_top_students(students))
print("Первый элемент по требованию:", next(filter_top_students(students)))



# Уровень 3 (10 минут):**
# Используя `reduce`, вычислите средний возраст отобранных студентов.

print(
    "Уровень 3 (средний возраст):",
    (lambda acc: acc[0] / acc[1])(
        reduce(
            lambda acc, s: (acc[0] + s["age"], acc[1] + 1),
            filter_top_students(students),
            (0, 0)
        )
    )
)