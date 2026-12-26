

# =====================================
# MUSIC COLLECTION SYSTEM
# =====================================

# FUNCTION 1: ADD SONG

def add_song():

    print("\n===== ADD NEW SONG =====")

    # Read existing songs
    songs = []

    file = open("songs.txt", "r")

    for line in file:
        details = line.strip().split(" | ")

        if len(details) == 5:
            songs.append(details)

    file.close()

    # Read existing playlists
    playlists = []

    file = open("playlists.txt", "r")

    for line in file:
        details = line.strip().split(" | ")

        if len(details) == 3:
            playlists.append(details)

    file.close()

    # Enter Song ID
    valid = False

    while valid == False:

        song_id = input("Enter Song ID (e.g. S021): ").strip()

        if len(song_id) != 4 or song_id[0] != "S" or not song_id[1:].isdigit():
            print("Invalid Song ID! Use format S001.")

        else:
            duplicate = False

            for song in songs:
                if song[0] == song_id:
                    duplicate = True

            if duplicate == True:
                print("Song ID already exists! Try again.")
            else:
                valid = True

    # Enter Song Title
    valid = False

    while valid == False:

        title = input("Enter Song Title: ").strip()

        if title == "":
            print("Song title cannot be empty!")
        else:
            valid = True

    # Enter Artist Name
    valid = False

    while valid == False:

        artist = input("Enter Artist Name: ").strip()

        if artist == "":
            print("Artist name cannot be empty!")
        else:
            valid = True

    # Enter Genre
    valid = False

    while valid == False:

        genre = input("Enter Genre: ").strip()

        if genre == "":
            print("Genre cannot be empty!")
        else:
            valid = True

    # Enter Playlist ID
    valid = False

    while valid == False:

        playlist_id = input("Enter Playlist ID (e.g. P01): ").strip()

        if len(playlist_id) != 3 or playlist_id[0] != "P" or not playlist_id[1:].isdigit():
            print("Invalid Playlist ID! Use format P01.")

        else:
            playlist_exists = False

            for playlist in playlists:
                if playlist[0] == playlist_id:
                    playlist_exists = True

            if playlist_exists == False:
                print("Playlist does not exist! Try again.")
            else:
                valid = True

    # Store new song details
    new_song = [song_id, title, artist, genre, playlist_id]

    # Save song into songs.txt
    file = open("songs.txt", "a")
    file.write(" | ".join(new_song) + "\n")
    file.close()

    # Create initial listening record
    new_record = [song_id, "0", "0"]

    # Save record into listening.txt
    file = open("listening.txt", "a")
    file.write(" | ".join(new_record) + "\n")
    file.close()

    # Display success message
    print("\nSong", song_id, "added successfully!")
    print("Initial play count: 0")
    print("Initial rating: 0")

# FUNCTION 2: UPDATE SONG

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

# =====================================
# FUNCTION 3: DELETE SONG (Member 2)
# =====================================
# Data files used (fields are separated by " | "):
#   songs.txt     : Song ID | Title | Artist | Genre | Playlist ID
#   listening.txt : Song ID | Play Count | Rating
# Deleting a song must remove it from BOTH files, so the two files
# always stay consistent with each other.


# HELPER: read a text file and return its records.
# Each record is a list of fields, for example ["S001", "Iris", "Goo Goo Dolls", ...].
# - Blank lines and lines with the wrong number of fields are skipped,
#   so one bad line cannot crash the program.
# - Returns None if the file does not exist (the caller then stops).
# (Same helper as in add_song.py and update_song.py.
#  Keep only ONE copy when merging into main.py.)
def load_records(filename, field_count):
    records = []

    try:
        with open(filename, "r") as file:
            for line in file:
                fields = line.strip().split(" | ")

                if line.strip() != "" and len(fields) == field_count:
                    records.append(fields)

    except FileNotFoundError:
        print("Error: " + filename + " file not found. Return to main menu.")
        return None

    return records


# MAIN FUNCTION: delete a song and its listening record
def delete_song():

    print("\n===== DELETE SONG =====")

    # ---------- STEP 1: Read the existing data ----------
    # Each file is read ONCE, here at the start.
    songs = load_records("songs.txt", 5)
    listening = load_records("listening.txt", 3)

    # If either file is missing, stop and go back to the main menu
    if songs is None or listening is None:
        return

    if len(songs) == 0:
        print("Error: No songs found. There is nothing to delete.")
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
        song_id = input("\nEnter Song ID to delete (or 0 to go back): ").strip().upper()

        if song_id == "0":
            print("Returning to main menu...")
            return

        # Search the list for a song with this ID
        for song in songs:
            if song[0] == song_id:
                selected_song = song  # found it

        if selected_song is None:
            print("Error: Song ID " + song_id + " not found. Please try again.")

    # ---------- STEP 4: Ask the user to confirm ----------
    print("\nFound: " + selected_song[1] + " - " + selected_song[2])
    print("  Song ID    : " + selected_song[0])
    print("  Genre      : " + selected_song[3])
    print("  Playlist ID: " + selected_song[4])

    # Only Y or N (or yes / no) are accepted, in upper or lower case.
    # Anything else is an error and the question is asked again.
    while True:
        answer = input("\nConfirm deletion (Y/N): ").strip().lower()

        if answer == "y" or answer == "yes":
            confirmed = True
            break
        elif answer == "n" or answer == "no":
            confirmed = False
            break
        else:
            print("Error: Please enter Y or N.")

    # If the user said no, nothing is changed
    if not confirmed:
        print("\nDeletion cancelled. No changes were made.")
        return

    # ---------- STEP 5: Remove the song from both lists ----------
    # We build NEW lists that keep only the records we want to keep.
    # (This is safer than removing items from a list while looping over it,
    #  which skips records and causes wrong results.)
    remaining_songs = []

    for song in songs:
        if song[0] != selected_song[0]:
            remaining_songs.append(song)

    remaining_listening = []
    removed_listening_count = 0

    for record in listening:
        if record[0] == selected_song[0]:
            removed_listening_count = removed_listening_count + 1  # this one is deleted
        else:
            remaining_listening.append(record)

    # ---------- STEP 6: Save both files ----------
    # "w" (write) replaces the whole file, so every remaining record is written again.
    try:
        with open("songs.txt", "w") as file:
            for song in remaining_songs:
                file.write(" | ".join(song) + "\n")

        with open("listening.txt", "w") as file:
            for record in remaining_listening:
                file.write(" | ".join(record) + "\n")

    except OSError:
        print("Error: Unable to save the changes. Check that the files are not open or protected.")
        return

    # ---------- STEP 7: Success message ----------
    print("\nSong " + selected_song[0] + " (" + selected_song[1] + ") deleted successfully.")

    if removed_listening_count > 0:
        print("Related listening record removed.")
    else:
        print("No related listening record was found.")

    print("Songs remaining: " + str(len(remaining_songs)))

# =====================================
# MAIN MENU
# =====================================

def main_menu():

    choice = ""

    while choice != "7":

        print("\n================================")
        print("       MUSIC COLLECTION SYSTEM")
        print("================================")
        print("1. Add Song")
        print("2. Update Song")
        print("3. Delete Song")
        print("4. Log Listening Activity")
        print("5. Display Playlist")
        print("6. Generate Summary")
        print("7. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":

            add_song()

        elif choice == "2":

            update_song()

        elif choice == "3":

            print("\nDelete Song function is not connected yet.")

        elif choice == "4":

            print("\nLog Listening Activity function is not connected yet.")

        elif choice == "5":

            print("\nDisplay Playlist function is not connected yet.")

        elif choice == "6":

            print("\nGenerate Summary function is not connected yet.")

        elif choice == "7":

            print("\nThank you for using Music Collection!")

        else:

            print("\nInvalid choice! Please enter 1 to 7.")


# =====================================
# RUN PROGRAM
# =====================================

main_menu()
