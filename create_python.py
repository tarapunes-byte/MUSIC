
# ===== Run this file ONCE to create the three data files =====
# Warning: it overwrites songs.txt, playlists.txt and listening.txt every time it runs.
# Do NOT include it in the final main program.
playlists = [
["P01", "All Nighters", "Study"],
["P02", "Gym Rat", "Exercise"],
["P03", "Sunday Mood", "Chill"],
["P04", "Lovebirds", "Romantic"],
["P05", "Feel The Beat", "Energetic"]
]
songs = [
["S001", "End of Beginning", "Djo", "Indie Pop", "P01"],
["S002", "Babydoll", "Dominic Fike", "Indie Pop", "P02"],
["S003", "Headlock", "Imogen Heap", "Indie Pop", "P01"],
["S004", "misses", "Dominic Fike", "Indie Pop", "P02"],
["S005", "Somebody to Love", "Justin Bieber", "Dance Pop", "P05"],
["S006", "Thriller", "Michael Jackson", "Dance Pop", "P05"],
["S007", "Beauty And A Beat", "Justin Bieber", "Dance Pop", "P05"],
["S008", "Billie Jean", "Michael Jackson", "Dance Pop", "P05"],
["S009", "Beat it", "Michael Jackson", "Dance Pop", "P02"],
["S010", "JUMP", "BLACKPINK", "Dance Pop", "P02"],
["S011", "Iris", "The Goo Goo Dolls", "Alternative Rock", "P04"],
["S012", "the cure", "Olivia Rodrigo", "Alternative Rock", "P03"],
["S013", "Mr Brightside", "The Killers", "Alternative Rock", "P01"],
["S014", "Every Breath You Take", "The Police", "Alternative Rock", "P04"],
["S015", "Do I Wanna Know?", "Arctic Monkeys", "Alternative Rock", "P04"],
["S016", "Smells Like Teen Spirit", "Nirvana", "Alternative Rock", "P03"],
["S017", "Linger", "The Cranberries", "Alternative Rock", "P01"],
["S018", "Let Down", "Radiohead", "Alternative Rock", "P04"],
["S019", "EoO", "Bad Bunny", "Latin Pop", "P02"],
["S020", "NUEVAYoL", "Bad Bunny", "Latin Pop", "P02"]
]
listening_record = [
["S001", "2", "1"], ["S002", "4", "2"], ["S003", "6", "3"], ["S004", "8",
"4"],
["S005", "10", "5"], ["S006", "1", "1"], ["S007", "3", "2"], ["S008", "5",
"3"],
["S009", "7", "4"], ["S010", "9", "5"], ["S011", "2", "1"], ["S012", "4",
"2"],
["S013", "6", "3"], ["S014", "8", "4"], ["S015", "10", "5"], ["S016", "1",
"1"],
["S017", "3", "2"], ["S018", "5", "3"], ["S019", "7", "4"], ["S020", "9",

"5"]
]

def write_file(filename, records):
"""Write a list of records to a text file, fields separated by ' | '."""
with open(filename, "w") as file:
for record in records:
file.write(" | ".join(record) + "\n")
print(filename, "created successfully!")

write_file("playlists.txt", playlists)
write_file("songs.txt", songs)
write_file("listening.txt", listening_record)