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
