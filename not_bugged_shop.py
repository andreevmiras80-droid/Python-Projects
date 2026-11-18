import json
from pathlib import Path

import numpy as np  


def load_shop(path: Path):
    """Читает shop.json и возвращает три массива NumPy: names, prices, sold.

    Функция ТОЛЬКО загружает и проверяет данные. Считать и печатать - не её дело.
    """

    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
    except FileNotFoundError as e:
        raise FileNotFoundError(f"Файл не найден: {path}") from e
    except json.JSONDecodeError as e:
        raise ValueError(f"Некорректный JSON в {path}: {e}") from e


    if not isinstance(data, dict):
        raise ValueError("Верхний уровень JSON должен быть словарём")

    products = data.get("products")
    if not isinstance(products, list) or not products:
        raise ValueError("Ключ 'products' должен быть непустым списком")

    # --- 3. Проходим по товарам и собираем три обычных списка
    names, prices, sold = [], [], []
    for i, item in enumerate(products):
        if not isinstance(item, dict):
            raise ValueError(f"Товар №{i} должен быть словарём, а не {type(item).__name__}")

        for key in ("name", "price", "sold"):
            if key not in item:
                raise ValueError(f"У товара №{i} нет ключа '{key}'")

        for key in ("price", "sold"):
            if not isinstance(item[key], (int, float)):
                raise ValueError(f"У товара №{i} поле '{key}' должно быть числом, а не {item[key]!r}")

        names.append(item["name"])
        prices.append(item["price"])
        sold.append(item["sold"])

    return np.array(names), np.array(prices), np.array(sold)


def main():
    names, prices, sold = load_shop(Path("shop.json"))
    print("Формы:", names.shape, prices.shape, sold.shape)  # (6,) (6,) (6,)


    revenue = prices * sold
    print("Общая выручка:", revenue.sum())

   
    best = np.argmax(sold)
    print(f"Самый продаваемый: {names[best]} ({sold[best]} шт.)")

  
    order = np.argsort(revenue)[::-1]
    print("По выручке (убывание):")
    for name, rev in zip(names[order], revenue[order]):
        print(f"  {name}: {rev}")


main()