class Product:
    def __init__(self, name: str, price: int):
        self.name = name
        self.price = price

    def __str__(self):
        return f"Товар: {self.name} — {self.price} тг"

    def __repr__(self):
        return f"Product(name='{self.name}', price={self.price})"

    def __eq__(self, other):
        if not isinstance(other, Product):
            return False
        return self.name.lower() == other.name.lower()

    # Магический метод для сложения через знак +
    def __add__(self, other):
        if isinstance(other, Product):
            # При сложении двух товаров возвращаем сумму их цен
            return self.price + other.price
        return NotImplemented


class Cart:
    def __init__(self):
        self.products = []

    def add_item(self, product: Product):
        self.products.append(product)

    # Магический метод для функции len()
    def __len__(self):
        return len(self.products)

    def __str__(self):
        return f"В корзине товаров: {len(self)}"


# --- Проверяем, как это работает ---
p1 = Product("Молоко", 500)
p2 = Product("Хлеб", 200)
p3 = Product("молоко", 600)  # Товар с тем же именем, но другой ценой

# 1. Проверяем __repr__ (когда товар лежит внутри списка)
print([p1, p2, p3]) 
# Выведет: [Product(name='Молоко', price=500), Product(name='Хлеб', price=200), Product(name='молоко', price=600)]

# 2. Проверяем __add__ (складываем цены товаров через +)
total_price = p1 + p2
print(f"Общая стоимость: {total_price} тг") 
# Выведет: Общая стоимость: 700 тг

# 3. Проверяем корзину и __len__
my_cart = Cart()
my_cart.add_item(p1)
my_cart.add_item(p2)


print(len(my_cart))  # Выведет: 3 (срабатывает __len__)
print(my_cart)       # Выведет: В корзине товаров: 3