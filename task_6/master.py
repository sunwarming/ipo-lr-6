# Николай Козик
# Программа сравнивает два случайных списка

import random

# Генерация списков
list1 = [random.randint(-10, 10) for _ in range(30)]
list2 = [random.randint(-10, 10) for _ in range(40)]

# Совпадающие значения
common = set(list1) & set(list2)

# Уникальные значения
unique1 = set(list1)
unique2 = set(list2)

# Ввод порога суммы
threshold = int(input("Введите порог суммы: "))

# Подсчёт пар с суммой < threshold
count_pairs = 0
for a in list1:
    for b in list2:
        if a + b < threshold:
            count_pairs += 1

# Вывод
print("Совпадающих значений:", len(common))
print("Уникальных в первом списке:", len(unique1))
print("Уникальных во втором списке:", len(unique2))
print("Количество пар с суммой меньше", threshold, ":", count_pairs)
