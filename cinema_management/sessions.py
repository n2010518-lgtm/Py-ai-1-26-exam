def add_session(sessions, movies, halls):
    for movie in movies:
        print(movie["id"], movie["title"])

    try:
        movie_id = int(input("Введите ID фильма: "))
    except ValueError:
        print("ID должен быть числом")
        return

    movie_found = False
    for movie in movies:
        if movie["id"] == movie_id:
            movie_found = True

    if not movie_found:
        print("Фильм не найден")
        return

    for hall in halls:
        print(hall["id"], hall["name"])

    try:
        hall_id = int(input("Введите ID кинозала: "))
    except ValueError:
        print("ID должен быть числом")
        return

    hall_found = False
    for hall in halls:
        if hall["id"] == hall_id:
            hall_found = True

    if not hall_found:
        print("Кинозал не найден")
        return

    date = input("Введите дату: ")
    time = input("Введите время: ")

    sessions.append({
        "id": len(sessions) + 1,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    })

    print("Сеанс добавлен!")


def show_sessions(sessions, movies, halls):
    if not sessions:
        print("Список сеансов пуст.")
        return

    for session in sessions:
        print(
            "ID:", session["id"],
            " ID фильма:", session["movie_id"],
            " ID зала:", session["hall_id"],
            " Дата:", session["date"],
            " Время:", session["time"]
        )
