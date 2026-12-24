# =====================================
# FUNCTION 2: UPDATE SONG DETAILS (Member 2)
# =====================================
# Data files used (fields are separated by " | "):
#   songs.txt     : Song ID | Title | Artist | Genre | Playlist ID
#   playlists.txt : Playlist ID | Playlist Name | Mood
# The Song ID itself is never changed, so listening.txt does not need updating.


# HELPER 1: read a text file and return its records.
# Each record is a list of fields, for example ["S001", "Iris", "Goo Goo Dolls", ...].
# - Blank lines and lines with the wrong number of fields are skipped,
#   so one bad line cannot crash the program.
# - Returns None if the file does not exist (the caller then stops).
# (Same helper as in add_song.py. Keep only ONE copy when merging into main.py.)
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


# HELPER 2: ask for a new value of one text field (title, artist or genre).
# - Pressing Enter returns "" which means "keep the old value".
# - The "|" symbol is rejected because it separates the fields in our text
#   files and would break the saved record.
def ask_new_text(field_name):
    while True:
        text = input("New " + field_name + " (Enter to keep): ").strip()

        if "|" in text:
            print("Error:", field_name, "cannot contain the | symbol.")
        else:
            return text


# MAIN FUNCTION: update the details of an existing song
def update_song():

    print("\n===== UPDATE SONG DETAILS =====")

    # ---------- STEP 1: Read the existing data ----------
    # songs.txt holds the songs to update, playlists.txt is used to check
    # that a new playlist ID really exists.
    songs = load_records("songs.txt", 5)
    playlists = load_records("playlists.txt", 3)

    # If either file is missing, stop and go back to the main menu
    if songs is None or playlists is None:
        return

    if len(songs) == 0:
        print("Error: No songs found. Please add songs first.")
        return

    # ---------- STEP 2: Show the songs so the user can choose ----------
    print("\nAvailable songs:")

    for song in songs:
        print("  " + song[0] + " - " + song[1] + " (" + song[2] + ")")

    # ---------- STEP 3: Find the song by its Song ID ----------
    # Keep asking until a real Song ID is typed, or the user types 0 to go back.
    # .upper() lets the user type "s005" and still match "S005".
    selected_song = None

    while selected_song is None:
        song_id = input("\nEnter Song ID to update (or 0 to go back): ").strip().upper()

        if song_id == "0":
            print("Returning to main menu...")
            return

        # Search the list for a song with this ID
        for song in songs:
            if song[0] == song_id:
                selected_song = song  # found it

        if selected_song is None:
            print("Error: Song ID", song_id, "not found. Please try again.")

    # ---------- STEP 4: Show the current details ----------
    print("\nCurrent details of " + selected_song[0] + ":")
    print("  Title      : " + selected_song[1])
    print("  Artist     : " + selected_song[2])
    print("  Genre      : " + selected_song[3])
    print("  Playlist ID: " + selected_song[4])
    print("\nType a new value, or press Enter to keep the current one.")

    # ---------- STEP 5: Ask for the new values ----------
    new_title = ask_new_text("title")
    new_artist = ask_new_text("artist")
    new_genre = ask_new_text("genre")

    # The playlist is checked against playlists.txt, so show the choices first
    print("\nAvailable playlists:")

    for playlist in playlists:
        print("  " + playlist[0] + " - " + playlist[1] + " (" + playlist[2] + ")")

    while True:
        new_playlist = input("New playlist ID (Enter to keep): ").strip().upper()

        # Empty means "keep the current playlist"
        if new_playlist == "":
            break

        # Otherwise the playlist must exist
        playlist_exists = False

        for playlist in playlists:
            if playlist[0] == new_playlist:
                playlist_exists = True

        if playlist_exists:
            break  # valid playlist, move on

        print("Error: Playlist", new_playlist, "does not exist. Choose one from the list above.")

    # ---------- STEP 6: Apply only the fields that really changed ----------
    # A field changes only if something was typed AND it is different from
    # the current value. selected_song is part of the songs list, so
    # changing it also changes the list that we save later.
    changed = False

    if new_title != "" and new_title != selected_song[1]:
        selected_song[1] = new_title
        changed = True

    if new_artist != "" and new_artist != selected_song[2]:
        selected_song[2] = new_artist
        changed = True

    if new_genre != "" and new_genre != selected_song[3]:
        selected_song[3] = new_genre
        changed = True

    if new_playlist != "" and new_playlist != selected_song[4]:
        selected_song[4] = new_playlist
        changed = True

    # Nothing changed, so there is no need to touch the file
    if not changed:
        print("\nNo changes were made to song " + selected_song[0] + ".")
        return

    # ---------- STEP 7: Save ALL songs back to songs.txt ----------
    # "w" (write) replaces the whole file, so every song is written again,
    # with only the edited song being different.
    try:
        with open("songs.txt", "w") as file:
            for song in songs:
                file.write(" | ".join(song) + "\n")

    except OSError:
        print("Error: Unable to save the changes. Check that songs.txt is not open or protected.")
        return

    # ---------- STEP 8: Success message ----------
    print("\nSong " + selected_song[0] + " updated successfully!")
    print("  Title      : " + selected_song[1])
    print("  Artist     : " + selected_song[2])
    print("  Genre      : " + selected_song[3])
    print("  Playlist ID: " + selected_song[4])


# Run this file directly to test the function.
# (This block is ignored when the file is imported or merged into main.py)
if __name__ == "__main__":
    update_song()
