

# =====================================
# MUSIC COLLECTION SYSTEM
# =====================================


# =====================================
# HELPER FUNCTION: LOAD RECORDS
# Used by update_song(), delete_song()
# and generate_summary()
# =====================================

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


# =====================================
# FUNCTION 1: ADD SONG
# =====================================

def add_song():

    print("\n===== ADD NEW SONG =====")

    songs = []

    file = open("songs.txt", "r")

    for line in file:
        details = line.strip().split(" | ")

        if len(details) == 5:
            songs.append(details)

    file.close()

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

        if title == "" or "|" in title:
            print("Song title cannot be empty or contain |!")
        else:
            valid = True

    # Enter Artist Name
    valid = False

    while valid == False:

        artist = input("Enter Artist Name: ").strip()

        if artist == "" or "|" in artist:
            print("Artist name cannot be empty or contain |!")
        else:
            valid = True

    # Enter Genre
    valid = False

    while valid == False:

        genre = input("Enter Genre: ").strip()

        if genre == "" or "|" in genre:
            print("Genre cannot be empty or contain |!")
        else:
            valid = True

    # Display available playlists
    print("\nAvailable Playlists:")

    for playlist in playlists:
        print(playlist[0], "-", playlist[1])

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

    file = open("listening.txt", "a")
    file.write(" | ".join(new_record) + "\n")
    file.close()

    print("\nSong", song_id, "added successfully!")
    print("Initial play count: 0")
    print("Initial rating: 0")


# =====================================
# FUNCTION 2: UPDATE SONG DETAILS
# =====================================

def ask_new_text(field_name):

    while True:

        text = input("New " + field_name + " (Enter to keep): ").strip()

        if "|" in text:
            print("Error:", field_name, "cannot contain the | symbol.")
        else:
            return text


def update_song():

    print("\n===== UPDATE SONG DETAILS =====")

    songs = load_records("songs.txt", 5)
    playlists = load_records("playlists.txt", 3)

    if songs is None or playlists is None:
        return

    if len(songs) == 0:
        print("Error: No songs found. Please add songs first.")
        return

    print("\nAvailable songs:")

    for song in songs:
        print("  " + song[0] + " - " + song[1] + " (" + song[2] + ")")

    selected_song = None

    while selected_song is None:

        song_id = input("\nEnter Song ID to update (or 0 to go back): ").strip().upper()

        if song_id == "0":
            print("Returning to main menu...")
            return

        for song in songs:
            if song[0] == song_id:
                selected_song = song

        if selected_song is None:
            print("Error: Song ID", song_id, "not found. Please try again.")

    print("\nCurrent details of " + selected_song[0] + ":")
    print("  Title      :", selected_song[1])
    print("  Artist     :", selected_song[2])
    print("  Genre      :", selected_song[3])
    print("  Playlist ID:", selected_song[4])

    print("\nType a new value, or press Enter to keep the current one.")

    new_title = ask_new_text("title")
    new_artist = ask_new_text("artist")
    new_genre = ask_new_text("genre")

    print("\nAvailable playlists:")

    for playlist in playlists:
        print("  " + playlist[0] + " - " + playlist[1] + " (" + playlist[2] + ")")

    while True:

        new_playlist = input("New playlist ID (Enter to keep): ").strip().upper()

        if new_playlist == "":
            break

        playlist_exists = False

        for playlist in playlists:
            if playlist[0] == new_playlist:
                playlist_exists = True

        if playlist_exists:
            break

        print("Error: Playlist", new_playlist, "does not exist. Choose one from the list above.")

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

    if not changed:
        print("\nNo changes were made to song " + selected_song[0] + ".")
        return

    try:
        with open("songs.txt", "w") as file:

            for song in songs:
                file.write(" | ".join(song) + "\n")

    except OSError:
        print("Error: Unable to save the changes.")
        return

    print("\nSong " + selected_song[0] + " updated successfully!")
    print("  Title      :", selected_song[1])
    print("  Artist     :", selected_song[2])
    print("  Genre      :", selected_song[3])
    print("  Playlist ID:", selected_song[4])


# =====================================
# FUNCTION 3: DELETE SONG
# =====================================

def delete_song():

    print("\n===== DELETE SONG =====")

    songs = load_records("songs.txt", 5)
    listening = load_records("listening.txt", 3)

    if songs is None or listening is None:
        return

    if len(songs) == 0:
        print("Error: No songs found. There is nothing to delete.")
        return

    print("\nAvailable songs:")

    for song in songs:
        print("  " + song[0] + " - " + song[1] + " (" + song[2] + ")")

    selected_song = None

    while selected_song is None:

        song_id = input("\nEnter Song ID to delete (or 0 to go back): ").strip().upper()

        if song_id == "0":
            print("Returning to main menu...")
            return

        for song in songs:
            if song[0] == song_id:
                selected_song = song

        if selected_song is None:
            print("Error: Song ID " + song_id + " not found. Please try again.")

    print("\nFound: " + selected_song[1] + " - " + selected_song[2])
    print("  Song ID    :", selected_song[0])
    print("  Genre      :", selected_song[3])
    print("  Playlist ID:", selected_song[4])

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

    if not confirmed:
        print("\nDeletion cancelled. No changes were made.")
        return

    remaining_songs = []

    for song in songs:
        if song[0] != selected_song[0]:
            remaining_songs.append(song)

    remaining_listening = []
    removed_listening_count = 0

    for record in listening:

        if record[0] == selected_song[0]:
            removed_listening_count = removed_listening_count + 1
        else:
            remaining_listening.append(record)

    try:

        with open("songs.txt", "w") as file:

            for song in remaining_songs:
                file.write(" | ".join(song) + "\n")

        with open("listening.txt", "w") as file:

            for record in remaining_listening:
                file.write(" | ".join(record) + "\n")

    except OSError:
        print("Error: Unable to save the changes.")
        return

    print("\nSong " + selected_song[0] + " (" + selected_song[1] + ") deleted successfully.")

    if removed_listening_count > 0:
        print("Related listening record removed.")
    else:
        print("No related listening record was found.")

    print("Songs remaining:", len(remaining_songs))


# =====================================
# FUNCTION 4: LOG LISTENING ACTIVITY
# =====================================

def log_listening():

    songs_file = "songs.txt"
    listening_file = "listening.txt"

    valid_songs = []

    try:

        with open(songs_file, "r") as file:

            for line in file:

                line = line.strip()

                if line:
                    parts = line.split(" | ")

                    if len(parts) == 5:
                        valid_songs.append(parts[0])

    except FileNotFoundError:
        print("Error: songs.txt not found. Check file location.")
        return

    records = []

    try:

        with open(listening_file, "r") as file:

            for line in file:

                line = line.strip()

                if line:
                    parts = line.split(" | ")

                    if len(parts) == 3:
                        records.append(parts)

    except FileNotFoundError:
        records = []

    song_id = input("Enter Song ID (e.g. S001): ").strip().upper()

    if not song_id or song_id not in valid_songs:
        print("Error: Song ID", song_id, "not found.")
        return

    found_record = None
    current_plays = 0

    for record in records:

        if record[0].upper() == song_id:
            found_record = record
            current_plays = int(record[1])
            break

    while True:

        plays_input = input(
            "Current plays for " + song_id + " are " +
            str(current_plays) + ". Enter additional plays: "
        )

        try:

            new_plays = int(plays_input)

            if new_plays < 1:
                print("Error: Additional plays must be at least 1.")

            else:
                break

        except ValueError:
            print("Error: Invalid input. Please enter a whole number.")

    while True:

        rating_input = input("Enter rating from 1 to 5: ")

        try:

            rating = int(rating_input)

            if rating < 1 or rating > 5:
                print("Error: Rating must be between 1 and 5 only.")

            else:
                break

        except ValueError:
            print("Error: Please enter a whole number from 1 to 5.")

    updated_plays = current_plays + new_plays

    if found_record is not None:

        found_record[1] = str(updated_plays)
        found_record[2] = str(rating)

    else:

        new_record = [song_id, str(updated_plays), str(rating)]
        records.append(new_record)

    with open(listening_file, "w") as file:

        for record in records:
            file.write(" | ".join(record) + "\n")

    print(
        "Success!", song_id,
        "has been updated -> Total plays:",
        updated_plays, "Rating:", rating, "/5"
    )


# =====================================
# FUNCTION 5: DISPLAY PLAYLIST
# =====================================

def display_playlist():

    print("\nAvailable Playlists")

    valid_ID = []

    try:

        with open("playlists.txt", "r") as file:

            for line in file:

                if line.strip():

                    data = line.strip().split(" | ")

                    if len(data) == 3:
                        print("ID:", data[0], ", Name:", data[1], ", Mood:", data[2])
                        valid_ID.append(data[0])

    except FileNotFoundError:
        print("Error: playlists.txt not found. Return to main menu.")
        return

    while True:

        target_ID = input(
            "Please enter the Playlist ID to view or enter 0 to go back: "
        ).strip().upper()

        if target_ID == "0":
            print("Returning to main menu.")
            return

        elif target_ID in valid_ID:
            print("Success! You selected playlist:", target_ID)
            break

        else:
            print("Error: Invalid Playlist ID! Please try again.")

    matched_song = []

    try:

        with open("songs.txt", "r") as file:

            for line in file:

                if line.strip():

                    data = line.strip().split(" | ")

                    if len(data) == 5 and data[4] == target_ID:

                        matched_song.append([
                            data[1], data[0], data[2], data[3]
                        ])

    except FileNotFoundError:
        print("Error: songs.txt not found. Return to main menu.")
        return

    if len(matched_song) == 0:
        print("Playlist", target_ID, "is currently empty. No songs to display.")
        return

    matched_song.sort()

    print("\nSongs in playlist", target_ID)

    listening_data = {}

    try:

        with open("listening.txt", "r") as file:

            for line in file:

                if line.strip():

                    data = line.strip().split(" | ")

                    if len(data) == 3:
                        listening_data[data[0]] = (data[1], data[2])

    except FileNotFoundError:
        print("Error: listening.txt not found. Return to main menu.")
        return

    print(
        f"{'Title':<25} | {'ID':<6} | {'Artist':<20} | "
        f"{'Genre':<20} | {'Plays':<6} | {'Rating'}"
    )

    print("-" * 91)

    for song in matched_song:

        plays, rating = listening_data.get(song[1], ("0", "N/A"))

        print(
            f"{song[0]:<25} | {song[1]:<6} | {song[2]:<20} | "
            f"{song[3]:<20} | {plays:<6} | {rating}"
        )


# =====================================
# FUNCTION 6: GENERATE LISTENING SUMMARY
# =====================================

def build_summary():

    # Read the three data files
    songs = load_records("songs.txt", 5)
    playlists = load_records("playlists.txt", 3)
    listening = load_records("listening.txt", 3)

    if songs is None or playlists is None or listening is None:
        return None

    if len(songs) == 0:
        print("Error: No songs found. Please add songs first.")
        return None

    # Link Song ID to play count
    plays_by_song = {}

    for record in listening:

        if record[1].isdecimal():
            plays_by_song[record[0]] = int(record[1])

    # Prepare playlist counts
    playlist_names = {}
    songs_per_playlist = {}

    for playlist in playlists:

        playlist_names[playlist[0]] = playlist[1]
        songs_per_playlist[playlist[0]] = 0

    # Count songs and plays by genre
    genre_plays = {}
    genre_names = {}
    highest_song_plays = 0
    top_songs = []

    for song in songs:

        title = song[1]
        genre = song[3]
        playlist_id = song[4]

        # Count songs per playlist
        if playlist_id in songs_per_playlist:

            songs_per_playlist[playlist_id] = songs_per_playlist[playlist_id] + 1

        else:

            songs_per_playlist[playlist_id] = 1
            playlist_names[playlist_id] = "Unknown playlist"

        # Get song plays
        if song[0] in plays_by_song:
            plays = plays_by_song[song[0]]
        else:
            plays = 0

        # Calculate total plays per genre
        genre_key = genre.lower()

        if genre_key in genre_plays:

            genre_plays[genre_key] = genre_plays[genre_key] + plays

        else:

            genre_plays[genre_key] = plays
            genre_names[genre_key] = genre

        # Find most-played song
        if plays > highest_song_plays:

            highest_song_plays = plays
            top_songs = [title]

        elif plays == highest_song_plays and plays > 0:

            top_songs.append(title)

    # Find genre with most plays
    highest_genre_plays = 0
    top_genres = []

    for genre_key in genre_plays:

        total = genre_plays[genre_key]

        if total > highest_genre_plays:

            highest_genre_plays = total
            top_genres = [genre_names[genre_key]]

        elif total == highest_genre_plays and total > 0:

            top_genres.append(genre_names[genre_key])

    # Prepare summary output
    lines = []

    lines.append("Songs per playlist:")

    for playlist_id in songs_per_playlist:

        lines.append(
            "  " + playlist_names[playlist_id] + " (" + playlist_id + "): "
            + str(songs_per_playlist[playlist_id])
        )

    lines.append("")

    # Display most-played song and genre
    if highest_song_plays == 0:

        lines.append("Most-played song: None (no plays recorded yet)")
        lines.append("Genre with most plays: None (no plays recorded yet)")

    else:

        if len(top_songs) == 1:

            lines.append(
                "Most-played song: " + top_songs[0]
                + " (" + str(highest_song_plays) + " plays)"
            )

        else:

            lines.append(
                "Most-played songs (tie, " + str(highest_song_plays)
                + " plays each): " + ", ".join(top_songs)
            )

        if len(top_genres) == 1:

            lines.append(
                "Genre with most plays: " + top_genres[0]
                + " (" + str(highest_genre_plays) + " plays)"
            )

        else:

            lines.append(
                "Genres with most plays (tie, "
                + str(highest_genre_plays)
                + " plays each): " + ", ".join(top_genres)
            )

    # Total plays per genre
    lines.append("")
    lines.append("Total plays per genre:")

    genre_list = []

    for genre_key in genre_plays:

        genre_list.append(
            [genre_plays[genre_key], genre_names[genre_key]]
        )

    genre_list.sort(reverse=True)

    for item in genre_list:

        lines.append("  " + item[1] + ": " + str(item[0]))

    return lines


# Main function: display listening summary
def generate_summary():

    print("\n===== LISTENING SUMMARY =====")

    lines = build_summary()

    if lines is None:
        return

    for line in lines:
        print(line)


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

        choice = input("Enter your choice: ").strip()

        if choice == "1":

            add_song()

        elif choice == "2":

            update_song()

        elif choice == "3":

            delete_song()

        elif choice == "4":

            log_listening()

        elif choice == "5":

            display_playlist()

        elif choice == "6":

            generate_summary()

        elif choice == "7":

            print("\nThank you for using Music Collection!")

        else:

            print("\nInvalid choice! Please enter 1 to 7.")


# =====================================
# RUN PROGRAM
# =====================================

if __name__ == "__main__":
    main_menu()
