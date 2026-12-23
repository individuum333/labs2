from functools import partial

# Уровень 1 (10 минут):**
# Напишите каррированную функцию filter_by(key, value, items), которая возвращает список элементов, у которых item[key] == value. 
# Используйте ручное каррирование (lambda).

filter_by = lambda key: lambda value: lambda items: [
    item for item in items if item.get(key) == value
]



# Уровень 2 (10 минут):**
# Используя functools.partial, создайте функцию filter_by_category на основе filter_by, которая фильтрует по ключу category.
filter_by_category = partial(filter_by, "category")



# Уровень 3 (10 минут):**
# Создайте каррированную функцию greater_than(threshold, x), возвращающую True, если x > threshold. Используйте её вместе
# с filter для отбора чисел из списка.
greater_than = lambda threshold: lambda x: x > threshold



# Проверка
print(filter_by("price")(10)([
    {"name": "apple", "price": 10},
    {"name": "banana", "price": 20}
]))

print(filter_by_category("fruit")([
    {"name": "apple", "category": "fruit"},
    {"name": "carrot", "category": "vegetable"},
    {"name": "banana", "category": "fruit"}
]))

print(list(filter(greater_than(5), [1, 6, 8, 2, 9])))

