movies = []

def add_movie(movie_id, title, year, genre):
    if not title or not genre:
        print("Error: Title and genre cannot be empty!")
        return

    if year < 1888:
        print("Error: Invalid movie year!")
        return

    for movie in movies:
        if movie["id"] == movie_id:
            print("Error: Movie ID already exists!")
            return

    movie = {
        "id": movie_id,
        "title": title,
        "year": year,
        "genre": genre
    }

    movies.append(movie)
    print("Movie added successfully!")

def show_movies():
    if not movies:
        print("No movies found!")
        return

    for movie in movies:
        print(f"ID: {movie['id']}")
        print(f"Title: {movie['title']}")
        print(f"Year: {movie['year']}")
        print(f"Genre: {movie['genre']}")
        print("-" * 30)

def delete_movie(movie_id):
    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            print("Movie deleted successfully!")
            return

    print("Error: Movie not found!")
