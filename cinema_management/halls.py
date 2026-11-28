def add_hall(halls): 
    name = input("Введите название кинозала: ").strip()

    if not name:
        print("Название не может быть пустым.")
        return

    try:
        rows = int(input("Введите количество рядов: "))
        seats = int(input("Введите количество мест в каждом ряду: "))
    except ValueError:
        print("Введите только числа!")
        return

    if rows <= 0 or seats <= 0:
        print("Числа должны быть больше нуля.")
        return

    hall_id = len(halls) + 1

    hall = {
        "id": hall_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats
    }

    halls.append(hall)
    print("Кинозал успешно добавлен!")


def show_halls(halls): 
    if not halls:
        print("Кинозалов пока нет.")
        return

    for hall in halls:
        print(f"ID: {hall['id']}")
        print(f"Название: {hall['name']}")
        print(f"Рядов: {hall['rows']}")
        print(f"Мест в ряду: {hall['seats_per_row']}")
        print("-" * 20)
