def add_movie(movies):
    name = input("Введите название фильма: ")
    duration = int(input("Введите длительность фильма в минутах: "))
    major_genre = input("Введите жанр фильма: ")

    movie = {
        "id": max([movie["id"] for movie in movies]) + 1 if movies else 1,
        "title": name,
        "duration": duration,
        "genre": major_genre
    }

    movies.append(movie)
    print("Фильм добавлен!")


    def show_movies(movies):
    if not movies:
        print("Список фильмов пуст.")
        return

    for movie in movies:
        print(
            f'ID: {movie["id"]}, '
            f'Название: {movie["title"]}, '
            f'Длительность: {movie["duration"]} мин., '
            f'Жанр: {movie["genre"]}'
        )


def delete_movie(movies):
    show_movies(movies)

    if not movies:
        return

    movie_id = int(input("Введите ID фильма для удаления: "))

    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Фильм удалён!")
            return

    print("Фильм с таким ID не найден.")

