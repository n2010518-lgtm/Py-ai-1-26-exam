def add_movie(movies):
    try:
        movie_id = int(input("Enter movie ID: "))
    except ValueError:
        print("Error: Invalid ID!")
        return

    for movie in movies:
        if movie["id"] == movie_id:
            print("Error: Movie with this ID already exists!")
            return

    title = input("Enter title: ").strip()
    if not title:
        print("Error: Title cannot be empty!")
        return

    try:
        year = int(input("Enter year: "))
    except ValueError:
        print("Error: Invalid year!")
        return

    genre = input("Enter genre: ").strip()

    movies.append({
        "id": movie_id,
        "title": title,
        "year": year,
        "genre": genre
    })
    print("Movie added successfully!")


def show_movies(movies):
    if not movies:
        print("No movies found!")
        return

    for movie in movies:
        print(f"ID: {movie['id']}")
        print(f"Title: {movie['title']}")
        print(f"Year: {movie['year']}")
        print(f"Genre: {movie['genre']}")
        print("-" * 30)


def delete_movie(movies):
    try:
        movie_id = int(input("Enter movie ID to delete: "))
    except ValueError:
        print("Error: Invalid ID!")
        return

    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Movie deleted successfully!")
            return

    print("Error: Movie not found!")
