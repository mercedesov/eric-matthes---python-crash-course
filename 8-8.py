
def make_album(artist, title):
    return {'artist': artist, 'title': title}

while True:
    print("\nEnter album information (or 'quit' to exit):")
    artist = input("Artist: ")
    if artist.lower() == 'quit':
        break
    title = input("Title: ")
    if title.lower() == 'quit':
        break

    album = make_album(artist, title)
    print(album)
