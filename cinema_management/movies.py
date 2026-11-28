def add_movie(movies):
    title = input("Введите название фильма: ").strip()
    if not title:
        print("Ошибка: название не может быть пустым.")
        return

    try:
        duration = int(input("Введите длительность (в минутах): "))
        if duration <= 0:
            print("Ошибка: длительность должна быть больше 0.")
            return
    except ValueError:
        print("Ошибка: введите число.")
        return

    movie_id = max((m["id"] for m in movies), default=0) + 1
    movies.append({
        "id": movie_id,
        "title": title,
        "duration": duration
    })
    print(f"Фильм '{title}' добавлен (ID: {movie_id}).")


def show_movies(movies):
    if not movies:
        print("Список фильмов пуст.")
        return

    for movie in movies:
        print(f"ID: {movie['id']} | Название: {movie['title']} | Длительность: {movie['duration']} мин.")


def delete_movie(movies):
    show_movies(movies)
    if not movies:
        return

    try:
        movie_id = int(input("Введите ID фильма для удаления: "))
    except ValueError:
        print("Ошибка: введите корректный числовой ID.")
        return

    for i, movie in enumerate(movies):
        if movie["id"] == movie_id:
            removed = movies.pop(i)
            print(f"Фильм '{removed['title']}' удалён.")
            return

    print(f"Фильм с ID {movie_id} не найден.")
