# =====================================
# FUNCTION 1: ADD NEW SONG (Member 1)
# =====================================
# Data files used (fields are separated by " | "):
#   songs.txt     : Song ID | Title | Artist | Genre | Playlist ID
#   playlists.txt : Playlist ID | Playlist Name | Mood
#   listening.txt : Song ID | Play Count | Rating


# HELPER 1: read a text file and return its records.
# Each record is a list of fields, for example ["S001", "Iris", "Goo Goo Dolls", ...].
# - Blank lines are skipped.
# - Lines with the wrong number of fields are skipped, so one bad line
#   cannot crash the program.
# - Returns None if the file does not exist (the caller then stops).
def load_records(filename, field_count):
    records = []

    try:
        with open(filename, "r") as file:
            for line in file:
                fields = line.strip().split(" | ")

                if line.strip() != "" and len(fields) == field_count:
                    records.append(fields)

    except FileNotFoundError:
        print("Error:", filename, "file not found. Return to main menu.")
        return None

    return records


# HELPER 2: keep asking until the user types valid text.
# Used for the title, artist and genre because they follow the same rules:
# - it cannot be empty
# - it cannot contain the "|" symbol, because "|" separates the fields in
#   our text files and would break the saved record
def ask_text(prompt, field_name):
    while True:
        text = input(prompt).strip()

        if text == "":
            print("Error:", field_name, "cannot be empty.")
        elif "|" in text:
            print("Error:", field_name, "cannot contain the | symbol.")
        else:
            return text


# MAIN FUNCTION: add a new song
def add_song():

    print("\n===== ADD NEW SONG =====")

    # ---------- STEP 1: Read the existing data ----------
    # We need songs.txt to check for duplicate IDs and playlists.txt
    # to check that the chosen playlist exists.
    songs = load_records("songs.txt", 5)
    playlists = load_records("playlists.txt", 3)

    # If either file is missing, stop and go back to the main menu
    if songs is None or playlists is None:
        return

    if len(playlists) == 0:
        print("Error: No playlists found. A playlist is needed before adding songs.")
        return

    # ---------- STEP 2: Song ID ----------
    # Must be "S" followed by 3 digits (e.g. S021) and must not already exist.
    # .upper() lets the user type "s021" and still get "S021".
    while True:
        song_id = input("Enter Song ID (e.g. S021): ").strip().upper()

        # Check the format: exactly 4 characters, first is S, the rest are digits.
        # (len is checked first, so an empty input never reaches song_id[0].)
        if len(song_id) != 4 or song_id[0] != "S" or not song_id[1:].isdigit():
            print("Error: Invalid Song ID. Use the format S001 (S followed by 3 digits).")
            continue  # ask again

        # Check that no existing song already uses this ID
        duplicate = False

        for song in songs:
            if song[0] == song_id:
                duplicate = True

        if duplicate:
            print("Error: Song ID", song_id, "already exists. Please try again.")
        else:
            break  # the ID is valid, move on

    # ---------- STEP 3: Title, artist and genre ----------
    title = ask_text("Enter Song Title: ", "Song title")
    artist = ask_text("Enter Artist Name: ", "Artist name")
    genre = ask_text("Enter Genre: ", "Genre")

    # ---------- STEP 4: Playlist ID ----------
    # Show the available playlists first so the user knows what to type
    print("\nAvailable playlists:")

    for playlist in playlists:
        print("  " + playlist[0] + " - " + playlist[1] + " (" + playlist[2] + ")")

    while True:
        playlist_id = input("Enter Playlist ID (e.g. P01): ").strip().upper()

        # Check that this playlist ID exists in playlists.txt
        playlist_exists = False

        for playlist in playlists:
            if playlist[0] == playlist_id:
                playlist_exists = True

        if playlist_exists:
            break  # the playlist is valid, move on

        print("Error: Playlist", playlist_id, "does not exist. Choose one from the list above.")

    # ---------- STEP 5: Save the new song ----------
    # The song goes into songs.txt.
    # Its listening record starts with play count 0 and rating 0.
    new_song = [song_id, title, artist, genre, playlist_id]
    new_record = [song_id, "0", "0"]

    try:
        # "a" (append) adds to the end of the file without erasing old records
        with open("songs.txt", "a") as file:
            file.write(" | ".join(new_song) + "\n")

        with open("listening.txt", "a") as file:
            file.write(" | ".join(new_record) + "\n")

    except OSError:
        print("Error: Unable to save the song. Check that the files are not open or protected.")
        return

    # ---------- STEP 6: Success message ----------
    print("\nSong " + song_id + " added successfully!")
    print("Initial play count: 0")
    print("Initial rating: 0")


# Run this file directly to test the function.
# (This block is ignored when the file is imported or merged into main.py)
if __name__ == "__main__":

  add_song()

