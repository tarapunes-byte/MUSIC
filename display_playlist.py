# =====================================
# FUNCTION 5: DISPLAY PLAYLIST (Member 4)
# =====================================
# Reads playlists.txt, songs.txt, and listening.txt without modifying them.


# HELPER: Load records from a text file into lists of fields.
# Skips blank or malformed lines, and returns None if any files missing.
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


# MAIN FUNCTION: Display songs in a selected playlist as a formatted table
def display_playlist():

    print("\n===== DISPLAY PLAYLIST =====")

    # ---------- STEP 1: Load playlists, songs, and listening data ----------
    playlists = load_records("playlists.txt", 3)
    songs = load_records("songs.txt", 5)
    listening = load_records("listening.txt", 3)

    # Return to menu if any data file is missing
    if playlists is None or songs is None or listening is None:
        return

    if len(playlists) == 0:
        print("Error: No playlists found. Add a song and create a playlist first.")
        return

    # ---------- STEP 2: Show the playlists so the user can choose ----------
    print("\nAvailable playlists:")

    for playlist in playlists:
        print("  " + playlist[0] + " - " + playlist[1] + " (" + playlist[2] + ")")

    # ---------- STEP 3: Ask for a Playlist ID ----------
    # Prompt for a valid Playlist ID (or 0 to go back to main menu)
    selected_playlist = None

    while selected_playlist is None:
        playlist_id = input("\nEnter Playlist ID (or 0 to go back): ").strip().upper()

        if playlist_id == "0":
            print("Returning to main menu...")
            return

        # Search the playlists for this ID
        for playlist in playlists:
            if playlist[0] == playlist_id:
                selected_playlist = playlist  # found it

        if selected_playlist is None:
            print("Error: Playlist " + playlist_id + " not found. Please try again.")

    # ---------- STEP 4: Map Song IDs to play counts and ratings ----------
    # A dictionary lets us look up a song's listening record quickly.
    plays_by_song = {}
    rating_by_song = {}

    for record in listening:
        plays_by_song[record[0]] = record[1]
        rating_by_song[record[0]] = record[2]

    # ---------- STEP 5: Collect the songs that belong to this playlist ----------
    # Collect songs in this playlist (leading lowercase title sorts A-Z case-insensitively)
    rows = []

    for song in songs:
        if song[4] == playlist_id:
            song_id = song[0]
            title = song[1]
            artist = song[2]
            genre = song[3]

            # Default to "0" plays unless a valid number is found
            plays = "0"

            if song_id in plays_by_song and plays_by_song[song_id].isdecimal():
                plays = plays_by_song[song_id]

            # Use rating only when between 1 and 5; otherwise "Not rated"
            rating = "Not rated"

            if song_id in rating_by_song and rating_by_song[song_id].isdecimal():
                if 1 <= int(rating_by_song[song_id]) <= 5:
                    rating = rating_by_song[song_id]

            rows.append([title.lower(), title, song_id, artist, genre, plays, rating])

    # Show clear message and stop if the playlist has no songs
    if len(rows) == 0:
        print("\nPlaylist " + selected_playlist[1] + " (" + playlist_id + ") is currently empty.")
        print("No songs to display.")
        return

    rows.sort()  # sort A-Z by lowercase title

    # ---------- STEP 6: Work out the column widths ----------
    # Calculate column widths from longest values so columns align
    title_width = len("Title")
    artist_width = len("Artist")
    genre_width = len("Genre")

    for row in rows:
        if len(row[1]) > title_width:
            title_width = len(row[1])

        if len(row[3]) > artist_width:
            artist_width = len(row[3])

        if len(row[4]) > genre_width:
            genre_width = len(row[4])

    # ---------- STEP 7: Display the table ----------
    # Print playlist header and formatted rows
    print("\nPlaylist: " + selected_playlist[1] + " (" + selected_playlist[2] + ")")

    header = ("Title".ljust(title_width) + " | " + "ID".ljust(6) + " | "
              + "Artist".ljust(artist_width) + " | " + "Genre".ljust(genre_width) + " | "
              + "Plays".ljust(6) + " | " + "Rating".ljust(9))

    print(header)
    print("-" * len(header))

    for row in rows:
        print(row[1].ljust(title_width) + " | " + row[2].ljust(6) + " | "
              + row[3].ljust(artist_width) + " | " + row[4].ljust(genre_width) + " | "
              + row[5].ljust(6) + " | " + row[6].ljust(9))

    print("-" * len(header))
    print("Total songs: " + str(len(rows)))


# Run this file directly to test the function.
# (This block is ignored when the file is imported or merged into main.py)
if __name__ == "__main__":
    display_playlist()