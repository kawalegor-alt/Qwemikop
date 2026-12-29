while True:
    print("=== ГЛАВНОЕ МЕНЮ ===")
    print("1. Поздороваться")
    print("2. Сложить два числа")
    print("0. Выход")
    choice = input("Выбери пункт: ")

    if choice == "1":
        name = input("Как тебя зовут? ")
        print(f"Привет, {name}!")
    elif choice == "2":
        a = int(input("Первое число: "))
        b = int(input("Второе число: "))
        print(f"Результат: {a + b}")
    elif choice == "0":
        print("Пока!")
        break
    else:
        print("Нет такого пункта.")
