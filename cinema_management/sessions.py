def add_session(sessions, movies, halls):
    try:
        movie_id = int(input("Введите ID фильма: ").strip())
        hall_id = int(input("Введите ID зала: ").strip())
    except ValueError:
        print("Ошибка: ID фильма и ID зала должны быть числами.")
        return

    date = input("Введите дату (например, 2026-11-30): ").strip()
    time = input("Введите время (например, 18:30): ").strip()

    if not date or not time:
        print("Ошибка: дата и время не могут быть пустыми.")
        return

    movie_exists = any(m.get("id") == movie_id for m in movies)
    if not movie_exists:
        print(f"Ошибка: фильм с ID {movie_id} не найден.")
        return

    hall_exists = any(h.get("id") == hall_id for h in halls)
    if not hall_exists:
        print(f"Ошибка: зал с ID {hall_id} не найден.")
        return

    session_id = max((s.get("id", 0) for s in sessions), default=0) + 1
    session = {
        "id": session_id,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "date": date,
        "time": time
    }
    sessions.append(session)
    print("Сеанс успешно добавлен!")
