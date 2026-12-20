"""Скрипт з меню для багаторазового виконання завдань практичної роботи №2."""
import lab2

# Відповідність пунктів меню функціям модуля lab2
TASKS = {
    "1": lab2.task_if2,
    "2": lab2.task_geom2,
    "3": lab2.task_series2,
}

MENU = "\nМеню: 1 - If2, 2 - Geom2, 3 - Series2, 0 - вихід"

if __name__ == "__main__":
    choice = ""
    while choice != "0":
        print(MENU)
        choice = input("Ваш вибір: ").strip()
        if choice in TASKS:
            # Функція повертає True, якщо завдання виконано без помилок
            if TASKS[choice]():
                print("Завдання виконано успішно.")
        elif choice != "0":
            print("Невірний номер завдання!")
    print("До побачення!")
