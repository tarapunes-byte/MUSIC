# =====================================
# FUNCTION 4: LOG LISTENING ACTIVITY (Member 3)
# =====================================
# Data files used (fields are separated by " | "):
#   songs.txt     : Song ID | Title | Artist | Genre | Playlist ID
#   listening.txt : Song ID | Play Count | Rating
# New plays are ADDED to the old play count, and the rating is replaced
# by the new rating (1 to 5).


# HELPER 1: read a text file and return its records.
# Each record is a list of fields, for example ["S001", "Iris", "Goo Goo Dolls", ...].
# - Blank lines and lines with the wrong number of fields are skipped,
#   so one bad line cannot crash the program.
# - Returns None if the file does not exist (the caller then stops).
# (Same helper as in the other function files. Keep only ONE copy when merging.)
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


# HELPER 2: keep asking until the user types a valid whole number.
# - minimum is the smallest allowed number.
# - maximum is the largest allowed number (use None for "no upper limit").
# .isdecimal() is used so that letters, symbols, decimals (1.5) and
# negative numbers (-3) are all rejected BEFORE int() is called,
# so int() can never crash.
def ask_whole_number(prompt, minimum, maximum):

    # Describe the rule once, so the error message always matches it
    if maximum is None:
        rule = "a whole number of at least " + str(minimum)
    else:
        rule = "a whole number from " + str(minimum) + " to " + str(maximum)

    while True:
        text = input(prompt).strip()

        if not text.isdecimal():
            print("Error: Please enter " + rule + ".")
        else:
            number = int(text)

            if number < minimum or (maximum is not None and number > maximum):
                print("Error: Please enter " + rule + ".")
            else:
                return number


# MAIN FUNCTION: record new plays and a rating for an existing song
def log_listening():

    print("\n===== LOG LISTENING ACTIVITY =====")

    # ---------- STEP 1: Read the existing data ----------
    # songs.txt tells us which Song IDs are real.
    songs = load_records("songs.txt", 5)

    # If songs.txt is missing, stop and go back to the main menu
    if songs is None:
        return

    if len(songs) == 0:
        print("Error: No songs found. Please add songs first.")
        return

    # listening.txt is read here instead of with load_records(), because a
    # missing listening file is allowed: it is simply created when we save.
    listening = []

    try:
        with open("listening.txt", "r") as file:
            for line in file:
                fields = line.strip().split(" | ")

                if line.strip() != "" and len(fields) == 3:
                    listening.append(fields)

    except FileNotFoundError:
        print("Note: listening.txt was not found. A new file will be created.")

    # ---------- STEP 2: Show the songs so the user can choose ----------
    print("\nAvailable songs:")

    for song in songs:
        print("  " + song[0] + " - " + song[1] + " (" + song[2] + ")")

    # ---------- STEP 3: Find the song by its Song ID ----------
    # Keep asking until a real Song ID is typed, or the user types 0 to go back.
    # .upper() lets the user type "s001" and still match "S001".
    selected_song = None

    while selected_song is None:
        song_id = input("\nEnter Song ID (or 0 to go back): ").strip().upper()

        if song_id == "0":
            print("Returning to main menu...")
            return

        # Search the songs list for this ID
        for song in songs:
            if song[0] == song_id:
                selected_song = song  # found it

        if selected_song is None:
            print("Error: Song ID " + song_id + " not found. Please try again.")

    # ---------- STEP 4: Find this song's current listening record ----------
    # If the song has no record yet, it starts with 0 plays and rating 0.
    # If a stored number is damaged (not a number), it is treated as 0
    # instead of crashing.
    found_record = None
    current_plays = 0
    current_rating = 0

    for record in listening:
        if record[0] == song_id:
            found_record = record

            if record[1].isdecimal():
                current_plays = int(record[1])

            if record[2].isdecimal():
                current_rating = int(record[2])

            break  # stop searching, we found it

    # ---------- STEP 5: Show the current activity ----------
    print("\nSong: " + selected_song[1] + " - " + selected_song[2])
    print("Current play count: " + str(current_plays))

    if current_rating == 0:
        print("Current rating: not rated yet")
    else:
        print("Current rating: " + str(current_rating) + "/5")

    # ---------- STEP 6: Ask for the new plays and rating ----------
    additional_plays = ask_whole_number("\nAdditional plays: ", 1, None)
    new_rating = ask_whole_number("New rating (1-5): ", 1, 5)

    # ---------- STEP 7: Work out the new totals ----------
    # The new plays are ADDED to the old count (not replaced).
    updated_plays = current_plays + additional_plays

    if found_record is not None:
        # The song already has a record, so update it
        found_record[1] = str(updated_plays)
        found_record[2] = str(new_rating)
    else:
        # The song has no record yet, so create one
        listening.append([song_id, str(updated_plays), str(new_rating)])

    # ---------- STEP 8: Save all records back to listening.txt ----------
    # "w" (write) replaces the whole file, so every record is written again,
    # with only this song's record being different.
    try:
        with open("listening.txt", "w") as file:
            for record in listening:
                file.write(" | ".join(record) + "\n")

    except OSError:
        print("Error: Unable to save the changes. Check that listening.txt is not open or protected.")
        return

    # ---------- STEP 9: Success message ----------
    print("\nListening activity saved!")
    print("Updated play count: " + str(updated_plays))
    print("Updated rating: " + str(new_rating))


# Run this file directly to test the function.
# (This block is ignored when the file is imported or merged into main.py)
if __name__ == "__main__":
    log_listening()