# Николай Козик
# Программа анализирует список из 100 случайных чисел

import random

# Генерация списка
numbers = [random.randint(-50, 50) for _ in range(100)]

# Группы
positives = [x for x in numbers if x > 0]
negatives = [x for x in numbers if x < 0]
zeros = [x for x in numbers if x == 0]
unique = set(numbers)
even = [x for x in numbers if x % 2 == 0]
odd = [x for x in numbers if x % 2 != 0]

# Вывод
print("Положительных:", len(positives))
print("Отрицательных:", len(negatives))
print("Нулевых:", len(zeros))
print("Уникальных:", len(unique))
print("Чётных:", len(even))
print("Нечётных:", len(odd))
