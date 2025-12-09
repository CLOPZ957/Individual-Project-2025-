import lyricsgenius as genius

api = genius.Genius("MLx9J2hYp20W_JDqmSabcdefghijk1234567890abcde")

song = api.search_song("Creepin'", "The Weeknd")
print(song.lyrics)