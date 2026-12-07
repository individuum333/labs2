import csv
import io
from typing import Optional


# ---------- уровень 1 ----------
# принимает строку CSV, возвращает список {колонка: строка}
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
# общая выручка = сумма quantity * price по всем строкам
def compute_revenue(rows: list[dict]) -> float:
    return sum(float(r["quantity"]) * float(r["price"]) for r in rows)


# ---------- уровень 3 ----------
# возвращает строку с максимальной выручкой (quantity * price)
def top_item(rows: list[dict]) -> Optional[dict]:
    if not rows:
        return None
    return max(rows, key=lambda r: float(r["quantity"]) * float(r["price"]))


# ---------- проверка чистоты ----------
def check_purity(csv_data: str) -> None:
    data = parse_csv(csv_data)
    snapshot = [dict(r) for r in data]   # снимок до вызовов

    top_item(data)                       # вызываю функции
    compute_revenue(data)

    assert data == snapshot              # проверка что вход не изменился
    assert parse_csv(csv_data) == parse_csv(csv_data)  # одинаковый вход -> одинаковый выход


# ---------- main ----------
def main() -> None:
    csv_data = """date,item,quantity,price
2024-01-01,apple,10,0.5
2024-01-01,banana,5,0.3

2024-01-02,laptop,1,1000
2024-01-03,apple,4,0.5
"""

    print("Строки:", parse_csv(csv_data))
    print("Выручка:", compute_revenue(parse_csv(csv_data)))
    print("Лучший товар:", top_item(parse_csv(csv_data)))

    # доп проверки
    assert len(parse_csv(csv_data)) == 4   # пустая строка пропущена
    # float хранится неточно, поэтому беру разницу по abs и сравниваю с очень малым числом
    assert abs(compute_revenue(parse_csv(csv_data)) - 1008.5) < 1e-9

    check_purity(csv_data)

    print("Все тесты пройдены ✅")

if __name__ == "__main__":
    main()