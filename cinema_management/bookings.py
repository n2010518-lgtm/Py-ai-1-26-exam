def add_booking(bookings, sessions, halls): pass
def show_bookings(bookings, sessions): pass
def cancel_booking(bookings): pass
def add_booking(bookings, sessions, halls):
    if len(sessions) == 0:
        print("Нет доступных сеансов")
        return

    print("Доступные сеансы:")
    for s in sessions:
        print(f"ID: {s['id']} | Фильм ID: {s['movie_id']} | Зал ID: {s['hall_id']} | Дата: {s['date']} | Время: {s['time']}")

    session_input = input("Введите ID сеанса: ")
    if not session_input.isdigit():
        print("ID должен быть числом")
        return
    session_id = int(session_input)

    current_session = None
    for s in sessions:
        if s["id"] == session_id:
            current_session = s
            break

    if current_session == None:
        print("Сеанс не найден")
        return

    current_hall = None
    for h in halls:
        if h["id"] == current_session["hall_id"]:
            current_hall = h
            break

    if current_hall == None:
        print("Зал не найден")
        return

    name = input("Введите имя клиента: ")
    if name == "":
        print("Имя не может быть пустым")
        return

    row_input = input(f"Введите ряд (от 1 до {current_hall['rows']}): ")
    seat_input = input(f"Введите место (от 1 до {current_hall['seats_per_row']}): ")

    if not row_input.isdigit() or not seat_input.isdigit():
        print("Ряд и место должны быть числами")
        return

    row = int(row_input)
    seat = int(seat_input)

    if row < 1 or row > current_hall["rows"] or seat < 1 or seat > current_hall["seats_per_row"]:
        print("Такого ряда или места нет в зале")
        return

    for b in bookings:
        if b["session_id"] == session_id and b["row"] == row and b["seat"] == seat:
            print("Это место уже занято")
            return

    if len(bookings) == 0:
        new_id = 1
    else:
        new_id = bookings[-1]["id"] + 1

    new_booking = {
        "id": new_id,
        "session_id": session_id,
        "customer_name": name,
        "row": row,
        "seat": seat
    }
    bookings.append(new_booking)
    print("Бронь успешно создана! ID брони:", new_id)
def show_bookings(bookings, sessions):
    if len(bookings) == 0:
        print("Бронирований пока нет")
        return

    print("Список бронирований:")
    for b in bookings:
        print(f"ID: {b['id']} | Сеанс ID: {b['session_id']} | Клиент: {b['customer_name']} | Ряд: {b['row']} | Место: {b['seat']}")
def cancel_booking(bookings):
    if len(bookings) == 0:
        print("Список бронирований пуст")
        return

    id_input = input("Введите ID бронирования для отмены: ")
    if not id_input.isdigit():
        print("ID должен быть числом")
        return
    booking_id = int(id_input)

    for b in bookings:
        if b["id"] == booking_id:
            bookings.remove(b)
            print("Бронирование отменено")
            return

    print("Бронирование с таким ID не найдено")
