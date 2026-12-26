
# =====================================
# MUSIC COLLECTION SYSTEM
# MAIN MENU - COMPLETE INTEGRATED CODE
# =====================================


# =====================================
# SHARED FUNCTION: LOAD RECORDS
# =====================================

def load_records(filename, field_count):

    records = []

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                parts = [part.strip() for part in line.split("|")]

                if len(parts) == field_count:
                    records.append(parts)

        return records

    except FileNotFoundError:
        print("Error: " + filename + " was not found.")
        return None


# =====================================
# FUNCTION 1: ADD SONG
# =====================================

def add_song():

    print("\n===== ADD NEW SONG =====")

    songs = load_records("songs.txt", 5)
    playlists = load_records("playlists.txt", 3)

    if songs is None or playlists is None:
        return

    song_ids = []

    for song in songs:
        song_ids.append(song[0])

    playlist_ids = []

    for playlist in playlists:
        playlist_ids.append(playlist[0])

    # Display available playlists
    print("\nAvailable Playlists:")

    for playlist in playlists:
        print(playlist[0] + " - " + playlist[1])

    # Song ID validation
    valid = False

    while valid == False:

        song_id = input("\nEnter Song ID (S001 format): ").strip()

        if len(song_id) != 4 or song_id[0] != "S" or not song_id[1:].isdigit():
            print("Invalid Song ID. Please use S followed by 3 digits.")

        elif song_id in song_ids:
            print("This Song ID already exists. Please enter another ID.")

        else:
            valid = True

    # Song title validation
    valid = False

    while valid == False:

        title = input("Enter Song Title: ").strip()

        if title == "":
            print("Song title cannot be empty.")

        elif "|" in title:
            print("The character | is not allowed.")

        else:
            valid = True

    # Artist validation
    valid = False

    while valid == False:

        artist = input("Enter Artist: ").strip()

        if artist == "":
            print("Artist cannot be empty.")

        elif "|" in artist:
            print("The character | is not allowed.")

        else:
            valid = True

    # Genre validation
    valid = False

    while valid == False:

        genre = input("Enter Genre: ").strip()

        if genre == "":
            print("Genre cannot be empty.")

        elif "|" in genre:
            print("The character | is not allowed.")

        else:
            valid = True

    # Playlist ID validation
    valid = False

    while valid == False:

        playlist_id = input("Enter Playlist ID: ").strip()

        if playlist_id == "":
            print("Playlist ID cannot be empty.")

        elif len(playlist_id) != 3 or playlist_id[0] != "P" or not playlist_id[1:].isdigit():
            print("Invalid Playlist ID. Please use P followed by 2 digits.")

        elif playlist_id not in playlist_ids:
            print("Playlist does not exist. Please choose an available playlist.")

        else:
            valid = True

    # Save song information
    try:
        with open("songs.txt", "a") as file:
            file.write(song_id + " | " + title + " | " + artist + " | " + genre + " | " + playlist_id + "\n")

        with open("listening.txt", "a") as file:
            file.write(song_id + " | 0 | 0\n")

    except OSError:
        print("Error: Unable to save the song.")
        return

    print("\nSong added successfully!")
    print("Song ID:", song_id)
    print("Title:", title)
    print("Artist:", artist)
    print("Play Count: 0")
    print("Rating: 0")


# =====================================
# HELPER FUNCTION: ASK FOR NEW TEXT
# =====================================

def ask_new_text(field_name):

    valid = False

    while valid == False:

        new_value = input("Enter new " + field_name + " (press Enter to keep current): ").strip()

        if new_value == "":
            return None

        elif "|" in new_value:
            print("The character | is not allowed.")

        else:
            return new_value


# =====================================
# FUNCTION 2: UPDATE SONG
# =====================================

def update_song():

    print("\n===== UPDATE SONG =====")

    songs = load_records("songs.txt", 5)
    playlists = load_records("playlists.txt", 3)

    if songs is None or playlists is None:
        return

    if len(songs) == 0:
        print("There are no songs available.")
        return

    print("\nAvailable Songs:")

    for song in songs:
        print(song[0] + " - " + song[1])

    song_id = input("\nEnter Song ID to update (or 0 to return): ").strip()

    if song_id == "0":
        return

    song_found = False

    for song in songs:

        if song[0] == song_id:

            song_found = True

            print("\nLeave a field blank to keep its current information.")

            new_title = ask_new_text("title")

            if new_title is not None:
                song[1] = new_title

            new_artist = ask_new_text("artist")

            if new_artist is not None:
                song[2] = new_artist

            new_genre = ask_new_text("genre")

            if new_genre is not None:
                song[3] = new_genre

            print("\nAvailable Playlists:")

            for playlist in playlists:
                print(playlist[0] + " - " + playlist[1])

            valid = False

            while valid == False:

                new_playlist = input("Enter new Playlist ID (press Enter to keep current): ").strip()

                if new_playlist == "":
                    valid = True

                elif new_playlist in [playlist[0] for playlist in playlists]:
                    song[4] = new_playlist
                    valid = True

                else:
                    print("Invalid Playlist ID. Please try again.")

            try:
                with open("songs.txt", "w") as file:

                    for record in songs:
                        file.write(" | ".join(record) + "\n")

                print("\nSong updated successfully!")

            except OSError:
                print("Error: Unable to update songs.txt.")

            break

    if song_found == False:
        print("Song ID not found.")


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
        print("There are no songs available.")
        return

    print("\nAvailable Songs:")

    for song in songs:
        print(song[0] + " - " + song[1])

    song_id = input("\nEnter Song ID to delete (or 0 to return): ").strip()

    if song_id == "0":
        return

    song_found = False

    for song in songs:

        if song[0] == song_id:
            song_found = True
            break

    if song_found == False:
        print("Song ID not found.")
        return

    confirm = input("Are you sure you want to delete this song? (Y/N): ").strip().upper()

    if confirm == "Y":

        new_songs = []
        new_listening = []

        for song in songs:

            if song[0] != song_id:
                new_songs.append(song)

        for record in listening:

            if record[0] != song_id:
                new_listening.append(record)

        try:
            with open("songs.txt", "w") as file:

                for song in new_songs:
                    file.write(" | ".join(song) + "\n")

            with open("listening.txt", "w") as file:

                for record in new_listening:
                    file.write(" | ".join(record) + "\n")

            print("Song deleted successfully!")

        except OSError:
            print("Error: Unable to delete the song.")

    elif confirm == "N":
        print("Song deletion cancelled.")

    else:
        print("Invalid choice. Deletion cancelled.")


# =====================================
# FUNCTION 4: LOG LISTENING ACTIVITY
# =====================================

def log_listening():

    print("\n===== LOG LISTENING ACTIVITY =====")

    songs = load_records("songs.txt", 5)

    if songs is None:
        return

    if len(songs) == 0:
        print("There are no songs available.")
        return

    song_ids = []

    print("\nAvailable Songs:")

    for song in songs:
        print(song[0] + " - " + song[1])
        song_ids.append(song[0])

    valid = False

    while valid == False:

        song_id = input("\nEnter Song ID: ").strip()

        if song_id not in song_ids:
            print("Song ID does not exist.")

        else:
            valid = True

    valid = False

    while valid == False:

        try:
            plays = int(input("Enter number of additional plays: "))

            if plays < 1:
                print("Number of plays must be at least 1.")

            else:
                valid = True

        except ValueError:
            print("Please enter a valid number.")

    valid = False

    while valid == False:

        try:
            rating = int(input("Enter rating (1-5): "))

            if rating < 1 or rating > 5:
                print("Rating must be between 1 and 5.")

            else:
                valid = True

        except ValueError:
            print("Please enter a number from 1 to 5.")

    listening = load_records("listening.txt", 3)

    if listening is None:
        listening = []

    record_found = False

    for record in listening:

        if record[0] == song_id:

            try:
                record[1] = str(int(record[1]) + plays)
            except ValueError:
                record[1] = str(plays)

            record[2] = str(rating)
            record_found = True
            break

    if record_found == False:
        listening.append([song_id, str(plays), str(rating)])

    try:
        with open("listening.txt", "w") as file:

            for record in listening:
                file.write(" | ".join(record) + "\n")

        print("\nListening activity saved successfully!")

    except OSError:
        print("Error: Unable to save listening activity.")


# =====================================
# FUNCTION 5: DISPLAY PLAYLIST
# =====================================

def display_playlist():

    print("\n===== DISPLAY PLAYLIST =====")

    playlists = load_records("playlists.txt", 3)
    songs = load_records("songs.txt", 5)
    listening = load_records("listening.txt", 3)

    if playlists is None or songs is None or listening is None:
        return

    print("\nAvailable Playlists:")

    for playlist in playlists:
        print(playlist[0] + " - " + playlist[1])

    playlist_id = input("\nEnter Playlist ID (or 0 to return): ").strip()

    if playlist_id == "0":
        return

    playlist_found = False

    for playlist in playlists:

        if playlist[0] == playlist_id:
            playlist_found = True
            print("\nPlaylist:", playlist[1])
            break

    if playlist_found == False:
        print("Playlist ID not found.")
        return

    playlist_songs = []

    for song in songs:

        if song[4] == playlist_id:
            playlist_songs.append(song)

    if len(playlist_songs) == 0:
        print("There are no songs in this playlist.")
        return

    # Sort songs alphabetically by title
    playlist_songs.sort(key=lambda song: song[1].lower())

    listening_data = {}

    for record in listening:

        try:
            listening_data[record[0]] = [record[1], record[2]]
        except IndexError:
            continue

    print("\nSong ID | Title | Artist | Genre | Play Count | Rating")

    for song in playlist_songs:

        if song[0] in listening_data:
            play_count = listening_data[song[0]][0]
            rating = listening_data[song[0]][1]

        else:
            play_count = "0"
            rating = "0"

        print(song[0] + " | " + song[1] + " | " + song[2] + " | " + song[3] + " | " + play_count + " | " + rating)


# =====================================
# FUNCTION 6: BUILD SUMMARY
# =====================================

def build_summary():

    songs = load_records("songs.txt", 5)
    playlists = load_records("playlists.txt", 3)
    listening = load_records("listening.txt", 3)

    if songs is None or playlists is None or listening is None:
        return None

    if len(songs) == 0:
        print("There are no songs available to generate a summary.")
        return None

    plays_by_song = {}

    for record in listening:

        try:
            if record[1].isdecimal():
                plays_by_song[record[0]] = int(record[1])
        except IndexError:
            continue

    # Count songs in each playlist
    playlist_counts = {}

    for playlist in playlists:
        playlist_counts[playlist[0]] = [playlist[1], 0]

    for song in songs:

        if song[4] in playlist_counts:
            playlist_counts[song[4]][1] += 1

    # Calculate total plays for each genre
    genre_plays = {}
    genre_names = {}

    for song in songs:

        genre_key = song[3].lower()

        if genre_key not in genre_plays:
            genre_plays[genre_key] = 0
            genre_names[genre_key] = song[3]

        genre_plays[genre_key] += plays_by_song.get(song[0], 0)

    # Find the most-played song
    highest_plays = -1
    most_played_songs = []

    for song in songs:

        play_count = plays_by_song.get(song[0], 0)

        if play_count > highest_plays:
            highest_plays = play_count
            most_played_songs = [song]

        elif play_count == highest_plays:
            most_played_songs.append(song)

    # Find genre with the most plays
    highest_genre_plays = -1
    highest_genres = []

    for genre_key in genre_plays:

        if genre_plays[genre_key] > highest_genre_plays:
            highest_genre_plays = genre_plays[genre_key]
            highest_genres = [genre_key]

        elif genre_plays[genre_key] == highest_genre_plays:
            highest_genres.append(genre_key)

    # Build summary lines
    lines = []

    lines.append("NUMBER OF SONGS PER PLAYLIST")

    for playlist_id in playlist_counts:
        playlist_name = playlist_counts[playlist_id][0]
        song_count = playlist_counts[playlist_id][1]

        lines.append(playlist_name + " (" + playlist_id + "): " + str(song_count) + " song(s)")

    lines.append("")
    lines.append("MOST-PLAYED SONG")

    for song in most_played_songs:
        lines.append(song[1] + " by " + song[2] + " - " + str(highest_plays) + " play(s)")

    lines.append("")
    lines.append("GENRE WITH THE MOST PLAYS")

    for genre_key in highest_genres:
        lines.append(genre_names[genre_key] + " - " + str(highest_genre_plays) + " play(s)")

    lines.append("")
    lines.append("TOTAL PLAYS PER GENRE")

    sorted_genres = sorted(
        genre_plays,
        key=lambda genre: genre_plays[genre],
        reverse=True
    )

    for genre_key in sorted_genres:
        lines.append(genre_names[genre_key] + ": " + str(genre_plays[genre_key]) + " play(s)")

    return lines


# =====================================
# FUNCTION 6: DISPLAY SUMMARY
# =====================================

def generate_summary():

    print("\n===== LISTENING SUMMARY =====")

    lines = build_summary()

    if lines is None:
        return

    for line in lines:
        print(line)


# =====================================
# FUNCTION 7: EXPORT SUMMARY TO FILE
# =====================================

def export_summary():

    print("\n===== EXPORT SUMMARY =====")

    # Build the same summary used by generate_summary()
    lines = build_summary()

    if lines is None:
        return

    # Save the summary into summary.txt
    try:
        with open("summary.txt", "w") as file:

            file.write("===== LISTENING SUMMARY =====\n")

            for line in lines:
                file.write(line + "\n")

    except OSError:
        print("Error: Unable to write summary.txt. Check that the file is not open or protected.")
        return

    # Confirm successful export
    print("Summary exported successfully to summary.txt!")

    print("\nFile contents:")
    print("===== LISTENING SUMMARY =====")

    for line in lines:
        print(line)

# =====================================
# MAIN MENU
# =====================================

def main_menu():

    choice = ""

    while choice != "8":

        print("\n================================")
        print("      MUSIC COLLECTION SYSTEM")
        print("================================")
        print("1. Add Song")
        print("2. Update Song")
        print("3. Delete Song")
        print("4. Log Listening Activity")
        print("5. Display Playlist")
        print("6. Generate Summary")
        print("7. Export Summary")
        print("8. Exit")
        print("================================")

        choice = input("Enter your choice (1-8): ").strip()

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
            export_summary()

        elif choice == "8":
            print("\nThank you for using the Music Collection System!")

        else:
            print("Invalid choice. Please enter a number from 1 to 8.")


# =====================================
# RUN MAIN MENU
# =====================================

if __name__ == "__main__":
    main_menu()


