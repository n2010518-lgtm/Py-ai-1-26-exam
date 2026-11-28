def add_hall(halls):
    name = input("Введите название зала: ").strip()
    if name == "":
        print("Название не может быть пустым")
        return

    rows_input = input("Введите количество рядов: ").strip()
    seats_input = input("Введите количество мест в ряду: ").strip()

    if not rows_input.isdigit() or not seats_input.isdigit():
        print("Ряды и места должны быть числами")
        return

    rows = int(rows_input)
    seats_per_row = int(seats_input)

    if rows <= 0 or seats_per_row <= 0:
        print("Ряды и места должны быть больше нуля")
        return

    if len(halls) == 0:
        new_id = 1
    else:
        new_id = halls[-1]["id"] + 1

    new_hall = {
        "id": new_id,
        "name": name,
        "rows": rows,
        "seats_per_row": seats_per_row
    }
    halls.append(new_hall)
    print("Зал добавлен!")


def show_halls(halls):
    if len(halls) == 0:
        print("Залов пока нет")
        return

    print("Список кинозалов:")
    for h in halls:
        total = h["rows"] * h["seats_per_row"]
        print(f"ID: {h['id']} | {h['name']} | Рядов: {h['rows']} | Мест в ряду: {h['seats_per_row']} | Всего мест: {total}")
