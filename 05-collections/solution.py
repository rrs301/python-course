movies = [
    {"title": "Up", "language": "English"},
    {"title": "Dangal", "language": "Hindi"},
]
movies.append({"title": "Coco", "language": "English"})

languages = {movies[0]["language"], movies[1]["language"], movies[2]["language"]}

print(movies[2]["title"])
print(len(movies))
print(languages)