# ===============================
# Завдання 1: Інкапсуляція
# ===============================

class User:
    def __init__(self, name, email, password):
        # Приватні поля (інкапсульовані)
        self.__name = name
        self.__email = email
        self.__password = password

    # --- Геттери ---
    def get_name(self):
        return self.__name

    def get_email(self):
        return self.__email

    def get_password(self):
        return self.__password

    # --- Сеттери ---
    def set_name(self, name):
        self.__name = name

    def set_email(self, email):
        self.__email = email

    def set_password(self, password):
        self.__password = password


# Створення об'єкта класу User
user1 = User("Максим", "maksym@example.com", "12345")

print("=== Завдання 1: Інкапсуляція ===")
print("Ім'я:", user1.get_name())
print("Електронна пошта:", user1.get_email())
print("Пароль:", user1.get_password())

# Змінимо дані
user1.set_name("Андрій")
user1.set_email("andrii@example.com")
user1.set_password("newpass")

print("\nПісля оновлення:")
print("Ім'я:", user1.get_name())
print("Електронна пошта:", user1.get_email())
print("Пароль:", user1.get_password())



# ===============================
# Завдання 2: Абстракція
# ===============================

from abc import ABC, abstractmethod
import math

# Абстрактний клас
class Shape(ABC):
    @abstractmethod
    def calculate_area(self):
        pass


# --- Підкласи ---
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def calculate_area(self):
        return self.width * self.height


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def calculate_area(self):
        return 0.5 * self.base * self.height


print("\n=== Завдання 2: Абстракція ===")

# Створення об'єктів
circle = Circle(5)
rectangle = Rectangle(4, 6)
triangle = Triangle(3, 8)

print(f"Площа кола: {circle.calculate_area():.2f}")
print(f"Площа прямокутника: {rectangle.calculate_area():.2f}")
print(f"Площа трикутника: {triangle.calculate_area():.2f}")



# ===============================
# Завдання 3: Приклад з реального коду
# ===============================

print("\n=== Завдання 3: Інкапсуляція та абстракція у реальному коді ===")

import requests

response = requests.get("https://api.github.com")

# Виведемо деяку інформацію
print("Код відповіді:", response.status_code)
print("Тип даних:", type(response.json()))

# Пояснення
print("""
У цьому прикладі:
- Інкапсуляція: об'єкт 'response' приховує внутрішні атрибути (наприклад, _content, _cookies),
  натомість ми користуємося публічними методами .json(), .text(), .status_code.
- Абстракція: ми просто викликаємо requests.get(url), не думаючи, як саме відбувається HTTP-запит.
""")
