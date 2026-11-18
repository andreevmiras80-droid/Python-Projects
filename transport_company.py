import math


def _validate_non_empty_str(value, field_name="Значение"):
    if not isinstance(value, str):
        raise TypeError(f"{field_name} должно быть строкой.")
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} не может быть пустым.")
    return cleaned


def _validate_number(
    value,
    *,
    allow_float=True,
    min_value=None,
    strictly_positive=False,
    field_name="Значение",
):
    if isinstance(value, bool):
        raise TypeError(f"{field_name} должно быть числом, а не bool.")

    allowed_types = (int, float) if allow_float else int
    if not isinstance(value, allowed_types):
        expected = "числом" if allow_float else "целым числом (int)"
        raise TypeError(f"{field_name} должно быть {expected}.")

    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError(f"{field_name} должно быть конечным числом.")

    if strictly_positive and value <= 0:
        raise ValueError(f"{field_name} должно быть больше нуля.")

    if min_value is not None and value < min_value:
        raise ValueError(f"{field_name} не может быть меньше {min_value}.")

    return value


class Product:
    def __init__(self, name, price, weight, quantity):
        self.name = name
        self.price = price
        self.weight = weight
        self.quantity = quantity

    def total_weight(self):
        return self.weight * self.quantity

    def total_price(self):
        return self.price * self.quantity

    def __str__(self):
        return (
            f"{self.name} — {self.quantity} шт. | "
            f"Вес: {self.total_weight()} кг | Стоимость: {self.total_price()} тг"
        )

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = _validate_non_empty_str(value, "Название товара")

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        self._price = _validate_number(
            value,
            allow_float=True,
            strictly_positive=True,
            field_name="Цена",
        )

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        self._weight = _validate_number(
            value,
            allow_float=True,
            strictly_positive=True,
            field_name="Вес",
        )

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        self._quantity = _validate_number(
            value,
            allow_float=False,
            strictly_positive=True,
            field_name="Количество",
        )


class StoreCompany:
    def __init__(self, name):
        self.name = name
        self.products = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = _validate_non_empty_str(value, "Название магазина")

    def add_product(self, product):
        self.products.append(product)

    def total_order_value(self):
        return sum(product.total_price() for product in self.products)

    def total_order_weight(self):
        return sum(product.total_weight() for product in self.products)

    def __str__(self):
        return (
            f"Магазин «{self.name}» | "
            f"Общий вес: {self.total_order_weight()} кг | "
            f"Общая выручка: {self.total_order_value()} тг"
        )


class LogisticsCompany:
    def __init__(self, name, max_weight_capacity=20000):
        self.name = name
        self.max_weight_capacity = max_weight_capacity
        self.stores = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = _validate_non_empty_str(value, "Название компании")

    @property
    def max_weight_capacity(self):
        return self._max_weight_capacity

    @max_weight_capacity.setter
    def max_weight_capacity(self, value):
        validated = _validate_number(
            value,
            allow_float=True,
            strictly_positive=True,
            field_name="Грузоподъемность",
        )
        if hasattr(self, "stores") and validated < self.total_cargo_weight():
            raise ValueError(
                "Грузоподъемность не может быть меньше общего веса заказов."
            )
        self._max_weight_capacity = validated

    def add_store(self, store):
        self.stores.append(store)

    def total_cargo_weight(self):
        return sum(store.total_order_weight() for store in self.stores)

    def can_transport(self):
        return self.total_cargo_weight() <= self.max_weight_capacity

    def highest_revenue_store(self):
        if not self.stores:
            return None
        return max(self.stores, key=lambda store: store.total_order_value())

    def highest_weight_store(self):
        if not self.stores:
            return None
        return max(self.stores, key=lambda store: store.total_order_weight())

    def print_report(self):
        print(f"=== ОТЧЕТ КОМПАНИИ «{self.name}» ===")
        print(f"Грузоподъемность фуры: {self.max_weight_capacity} кг\n")

        if not self.stores:
            print("Список магазинов пуст.")
            return

        for store in self.stores:
            print(f"Магазин: «{store.name}»")
            for product in store.products:
                print(f"  - {product}")
            print(
                f"  Итого по магазину: вес = {store.total_order_weight()} кг, "
                f"выручка = {store.total_order_value()} тг\n"
            )

        best_revenue = self.highest_revenue_store()
        heaviest_store = self.highest_weight_store()
        total_weight = self.total_cargo_weight()

        print("=== АНАЛИТИКА ===")
        print(
            f"Самый выгодный рейс: «{best_revenue.name}» "
            f"({best_revenue.total_order_value()} тг)"
        )
        print(
            f"Самый тяжелый груз: «{heaviest_store.name}» "
            f"({heaviest_store.total_order_weight()} кг)"
        )
        print(f"Общий вес всех заказов: {total_weight} / {self.max_weight_capacity} кг")

        if self.can_transport():
            free_space = self.max_weight_capacity - total_weight
            print(f"Статус загрузки: OK (осталось запаса {free_space} кг)")
        else:
            overload = total_weight - self.max_weight_capacity
            print(f"Статус загрузки: ПЕРЕГРУЗ на {overload} кг!")


if __name__ == "__main__":
    magnum = StoreCompany("Magnum")
    magnum.add_product(Product("Молоко", 550, 1.0, 500))
    magnum.add_product(Product("Сахар (мешок)", 18000, 50.0, 120))

    small = StoreCompany("Small")
    small.add_product(Product("Мука", 3200, 10.0, 300))
    small.add_product(Product("Масло подсолнечное", 850, 0.9, 1000))

    logistics = LogisticsCompany("Global Trans", max_weight_capacity=15000)
    logistics.add_store(magnum)
    logistics.add_store(small)

    logistics.print_report()