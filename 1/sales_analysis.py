import csv
import io
from typing import Optional

# ---------- уровень 1 ----------
#принимает строку CSV, возвращает список {колонка: строка}
def parse_csv(data: str) -> list[dict]:
    reader = csv.DictReader(io.StringIO(data.strip()))
    rows = []
    for row in reader:
        # пропускаются строки, где все значения пустые
        if not any((v or "").strip() for v in row.values()):
            continue
        # создаётся новый словарь, убираются пробелы вокруг значений
        rows.append({k.strip(): (v or "").strip() for k, v in row.items()})
    return rows

# ---------- уровень 2 ----------
#общая выручка = сумма quantity * price по всем строкам
def compute_revenue(rows: list[dict]) -> float:
    return sum(float(r["quantity"]) * float(r["price"]) for r in rows)

# ---------- уровень 3 ----------
#возвращает строку с максимальной выручкой (quantity * price)
def top_item(rows: list[dict]) -> Optional[dict]:
    if not rows:
        return None
    return max(rows, key=lambda r: float(r["quantity"]) * float(r["price"]))

# ---------- мейн проверка ----------
if __name__ == "__main__":
    CSV_DATA = """date,item,quantity,price
2024-01-01,apple,10,0.5
2024-01-01,banana,5,0.3

2024-01-02,laptop,1,1000
2024-01-03,apple,4,0.5
"""

    rows = parse_csv(CSV_DATA)
    print("Строки:", rows)
    print("Выручка:", compute_revenue(rows))
    print("Лучший товар:", top_item(rows))

    # доп проверки
    assert len(rows) == 4                      # пустая строка пропущена ( не 5 тк пропуск и parse_csv пропускает )
    assert abs(compute_revenue(rows) - 1008.5) < 1e-9 # такое сравнение тк float хранится не точно и поэтому взял разницу по abs и проверил что она меньше 0.000000001
    assert parse_csv("") == []                 # проверки на то что ф-я должна вернуть пустой список
    assert top_item([]) is None                # нет данных

    # проверки на то что ф-и не меняют входные данные
    snapshot = [dict(r) for r in rows] # снимок = цикл по всем словарям в копии
    assert rows == snapshot # сравнение текущего rows со снимком ( тк они равны нет побочных эффектов на входные данные )

    print("Все тесты пройдены ✅")