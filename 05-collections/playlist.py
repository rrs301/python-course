genres = ("Pop", "Rock", "Jazz")
print(genres)

songs = [
    {"title": "Sunrise", "artist": "Maya", "genre": "Pop"},
    {"title": "Night Drive", "artist": "Arjun", "genre": "Rock"},
]

print(songs[0]["title"])
songs[1]["genre"] = "Jazz"
print(songs[1])

artists = {songs[0]["artist"], songs[1]["artist"]}
print(artists)

title = input("Song title: ").strip().title()
artist = input("Artist: ").strip().title()
genre = input("Genre: ").strip().title()

if genre in genres:
    songs.append({"title": title, "artist": artist, "genre": genre})
    artists.add(artist)
    print(f"Added {title} by {artist}")
else:
    print(f"{genre} is not allowed. Choose from {genres}")

print(f"Songs: {len(songs)}")
print(songs)
print(artists)