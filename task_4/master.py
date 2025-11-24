# Николай Козик
# Программа ищет строки с подстрокой, сортирует их по длине

# Ввод подстроки
substring = input("Введите строку для поиска: ")

# Чтение файла
with open("text.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()

# Поиск строк с подстрокой
matched = [line.strip() for line in lines if substring in line]

# Сортировка по длине
matched.sort(key=len)

# Вывод результатов
print("\nНайденные строки:")
for line in matched:
    print(line)

print("\nКоличество найденных строк:", len(matched))
