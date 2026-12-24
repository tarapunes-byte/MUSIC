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


# Run this file directly to test the function.
# (This block is ignored when the file is imported or merged into main.py)
if __name__ == "__main__":
    delete_song()
