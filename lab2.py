"""Модуль з функціями для практичної роботи №2 (варіант 2)."""


def task_if2():
    """If2. Дано ціле число. Якщо воно є додатним, то відняти від нього 8;
    в іншому випадку додати до нього 6. Вивести отримане число.
    """
    try:
        num = int(input("Введіть ціле число: "))
    except ValueError:
        print("Помилка: потрібно ввести ціле число!")
        return False
    # Додатне число зменшуємо на 8, інакше (нуль або від'ємне) збільшуємо на 6
    if num > 0:
        num -= 8
    else:
        num += 6
    print("Отримане число:", num)
    return True


def task_geom2():
    """Geom2. Дано координати n точок (x, y) на площині. Визначити кількість
    точок, що потрапляють у світло-зелену область варіанта 2: прямокутник
    зі сторонами a (по осі y) та b (по осі x), у центрі якого розташоване
    коло діаметром a. Область складається з лівої частини прямокутника
    без кола та правої половини кола.
    """
    # Введення розмірів прямокутника
    try:
        a = float(input("Висота прямокутника a = "))
        b = float(input("Ширина прямокутника b = "))
    except ValueError:
        print("Помилка: a і b мають бути числами!")
        return False
    if a <= 0 or b <= 0:
        print("Помилка: сторони мають бути додатними!")
        return False
    if a > b:
        print("Помилка: коло не вміщується (потрібно a <= b)!")
        return False

    # Введення кількості точок
    try:
        n = int(input("Кількість точок n = "))
    except ValueError:
        print("Помилка: n має бути цілим числом!")
        return False
    if n <= 0:
        print("Помилка: n має бути більшим за 0!")
        return False

    # Введення координат точок
    points = []
    try:
        for i in range(n):
            x = float(input(f"x{i + 1} = "))
            y = float(input(f"y{i + 1} = "))
            points.append((x, y))
    except ValueError:
        print("Помилка: координати мають бути числами!")
        return False

    # Параметри кола: центр у середині прямокутника, радіус a / 2
    cx, cy, r = b / 2, a / 2, a / 2

    count = 0
    for x, y in points:
        in_rect = 0 <= x <= b and 0 <= y <= a
        # Квадрат відстані до центру кола порівнюємо з квадратом радіуса
        dist2 = (x - cx) ** 2 + (y - cy) ** 2
        in_circle = dist2 <= r ** 2
        # Ліва частина прямокутника поза колом
        left_part = in_rect and x <= cx and not in_circle
        # Права половина кола
        right_half = x >= cx and in_circle
        if left_part or right_half:
            count += 1
            print(f"Точка ({x}; {y}) потрапляє в область")
        else:
            print(f"Точка ({x}; {y}) не потрапляє в область")
    print("Кількість точок у світло-зеленій області:", count)
    return True


def task_series2():
    """Series2. Дослідити на збіжність ряд
    sum_{n=1}^{inf} (1*5*9*...*(4n-3)) / (4n-2)!!.
    Обчислення припиняється, коли |u_n| < e (ряд збігається)
    або |u_n| > g (ряд розбігається).
    """
    g = 1e5  # межа для розбіжного ряду
    try:
        e = float(input("Точність e (від 1e-20 до 1e-5): "))
    except ValueError:
        print("Помилка: e має бути числом!")
        return False
    if not 1e-20 <= e <= 1e-5:
        print("Помилка: e має лежати в діапазоні від 1e-20 до 1e-5!")
        return False

    n = 1
    u = 1 / 2  # перший член: 1 / 2!! = 1 / 2
    s = u
    print(f"n = {n:3d}   u = {u:.6e}   S = {s:.12f}")
    try:
        while e <= abs(u) <= g:
            # Наступний член через попередній:
            # u(n+1) = u(n) * (4n + 1) / ((4n) * (4n + 2)),
            # бо в чисельнику додається множник 4n + 1,
            # а в знаменнику (подвійний факторіал) множники 4n та 4n + 2
            u = u * (4 * n + 1) / ((4 * n) * (4 * n + 2))
            n += 1
            s += u
            print(f"n = {n:3d}   u = {u:.6e}   S = {s:.12f}")
    except (ZeroDivisionError, OverflowError) as err:
        print("Помилка обчислення:", err)
        return False

    if abs(u) < e:
        print(f"Ряд збігається, сума S = {s:.12f} (кількість членів: {n})")
    else:
        print(f"Ряд розбігається: |u{n}| > {g}")
    return True
