from dataclasses import dataclass
from typing import TypeVar, Generic, Callable, Optional, Iterator
from operator import itemgetter
from functools import partial

T = TypeVar("T")
U = TypeVar("U")

# Иммутабельные исходные данные (кортеж словарей)
orders = (
    {"id": 1, "total": 1500, "status": "paid"},
    {"id": 2, "total": 2300, "status": "pending"},
    {"id": 3, "total": 850, "status": "paid"},
)

# Уровень 1 (10 минут):**
# Используя map, извлеките список сумм заказов (total) из списка заказов.

lazy_totals = map(itemgetter("total"), orders)



# Уровень 2: Реализуйте класс OptionalBox с методом map, который применяет функцию к значению, если оно не None.
# иммутабельный функтор OptionalBox с отложенным вычислением
# Внутри хранится безаргументная функция (thunk), вычисляемая только при извлечении (.get())

@dataclass(frozen=True)
class OptionalBox(Generic[T]):
    _thunk: Callable[[], Optional[T]]

    map = lambda self, func: OptionalBox(
        lambda: func(val) if (val := self._thunk()) is not None else None
    )
    get = lambda self: self._thunk()


# Уровень 3: безопасный ленивый поиск заказа по id через filter + next + OptionalBox

find_order = lambda target_id: OptionalBox(
    lambda: next(filter(lambda o: o["id"] == target_id, orders), None)
)

print("Уровень 3 (найден):", find_order(1).map(itemgetter("total")).get())
print("Уровень 3 (не найден):", find_order(4).map(itemgetter("total")).get())


# Уровень 4: проверка законов функтора (тождественность и композиция)

box = find_order(1).map(itemgetter("total"))
f = lambda x: round(x * 1.2, 2)
g = lambda x: f"{x} руб."

print("Закон 1 (тождественность):", box.map(lambda x: x).get() == box.get())
print("Закон 2 (композиция):", box.map(f).map(g).get() == box.map(lambda x: g(f(x))).get())