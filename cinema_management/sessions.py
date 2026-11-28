def add_session(sessions, movies, halls):
    movie_id = int(input("Введите ID фильма: "))
    hall_id = int(input("Введите ID зала: "))
    date = input("Введите дату (например, 2026-11-30): ")
    time = input("Введите время (например, 18:30): ")

    session_id = len(sessions) + 1
    session = {
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    }
    sessions.append(session)
    print("Сеанс успешно добавлен!")
