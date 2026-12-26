
# =====================================
# FUNCTION 6: GENERATE LISTENING SUMMARY (Member 5)
# =====================================
# Data files used (fields are separated by " | "):
#   songs.txt     : Song ID | Title | Artist | Genre | Playlist ID
#   playlists.txt : Playlist ID | Playlist Name | Mood
#   listening.txt : Song ID | Play Count | Rating
# This function only READS the files. It never changes them.
# The summary shows: songs per playlist, the most-played song,
# total plays per genre and the genre with the most plays.


# HELPER 1: read a text file and return its records.
# Each record is a list of fields, for example ["S001", "Iris", "Goo Goo Dolls", ...].
# - Blank lines and lines with the wrong number of fields are skipped,
#   so one bad line cannot crash the program (this prevents IndexError).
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


# HELPER 2: work out the summary and return it as a list of text lines.
# It is separate from generate_summary() so that export_summary() can reuse it.
# That way the screen and summary.txt always show exactly the same summary.
# Returns None if the summary cannot be created (an error is already printed).
def build_summary():

    # ---------- STEP 1: Read the three data files ----------
    songs = load_records("songs.txt", 5)
    playlists = load_records("playlists.txt", 3)
    listening = load_records("listening.txt", 3)

    # If any file is missing, stop
    if songs is None or playlists is None or listening is None:
        return None

    if len(songs) == 0:
        print("Error: No songs found. Please add songs first.")
        return None

    # ---------- STEP 2: Link each Song ID to its play count ----------
    # A dictionary lets us look up a song's plays quickly.
    # .isdecimal() makes sure the play count is a real number before int() is
    # used, so a damaged value is ignored (treated as 0) instead of crashing.
    plays_by_song = {}

    for record in listening:
        if record[1].isdecimal():
            plays_by_song[record[0]] = int(record[1])

    # ---------- STEP 3: Prepare the playlist counts ----------
    # Every playlist starts at 0, so a playlist with no songs is still shown.
    playlist_names = {}
    songs_per_playlist = {}

    for playlist in playlists:
        playlist_names[playlist[0]] = playlist[1]
        songs_per_playlist[playlist[0]] = 0

    # ---------- STEP 4: Go through every song once ----------
    # While looping we collect:
    #   - the number of songs in each playlist
    #   - the total plays of each genre
    #   - the most-played song(s)
    genre_plays = {}   # lower case genre -> total plays
    genre_names = {}   # lower case genre -> how it was first written
    highest_song_plays = 0
    top_songs = []

    for song in songs:
        title = song[1]
        genre = song[3]
        playlist_id = song[4]

        # Count the song in its playlist.
        # A playlist ID that is not in playlists.txt is shown as "Unknown playlist".
        if playlist_id in songs_per_playlist:
            songs_per_playlist[playlist_id] = songs_per_playlist[playlist_id] + 1
        else:
            songs_per_playlist[playlist_id] = 1
            playlist_names[playlist_id] = "Unknown playlist"

        # Get this song's plays (0 if it has no listening record)
        if song[0] in plays_by_song:
            plays = plays_by_song[song[0]]
        else:
            plays = 0

        # Add the plays to the genre total.
        # The genre is compared in lower case, so "Pop" and "pop" count as
        # the same genre instead of being split into two.
        genre_key = genre.lower()

        if genre_key in genre_plays:
            genre_plays[genre_key] = genre_plays[genre_key] + plays
        else:
            genre_plays[genre_key] = plays
            genre_names[genre_key] = genre

        # Track the most-played song. If two songs tie, keep both.
        if plays > highest_song_plays:
            highest_song_plays = plays
            top_songs = [title]
        elif plays == highest_song_plays and plays > 0:
            top_songs.append(title)

    # ---------- STEP 5: Find the genre(s) with the most plays ----------
    highest_genre_plays = 0
    top_genres = []

    for genre_key in genre_plays:
        total = genre_plays[genre_key]

        if total > highest_genre_plays:
            highest_genre_plays = total
            top_genres = [genre_names[genre_key]]
        elif total == highest_genre_plays and total > 0:
            top_genres.append(genre_names[genre_key])

    # ---------- STEP 6: Build the lines of text ----------
    lines = []

    lines.append("Songs per playlist:")

    for playlist_id in songs_per_playlist:
        lines.append("  " + playlist_names[playlist_id] + " (" + playlist_id + "): "
                     + str(songs_per_playlist[playlist_id]))

    lines.append("")

    # If nobody has played anything yet, there is no "most played" to show
    if highest_song_plays == 0:
        lines.append("Most-played song: None (no plays recorded yet)")
        lines.append("Genre with most plays: None (no plays recorded yet)")
    else:
        if len(top_songs) == 1:
            lines.append("Most-played song: " + top_songs[0]
                         + " (" + str(highest_song_plays) + " plays)")
        else:
            lines.append("Most-played songs (tie, " + str(highest_song_plays)
                         + " plays each): " + ", ".join(top_songs))

        if len(top_genres) == 1:
            lines.append("Genre with most plays: " + top_genres[0]
                         + " (" + str(highest_genre_plays) + " plays)")
        else:
            lines.append("Genres with most plays (tie, " + str(highest_genre_plays)
                         + " plays each): " + ", ".join(top_genres))

    # Total plays per genre, highest first.
    # Each item is [total, genre name], so sort() orders by the total.
    lines.append("")
    lines.append("Total plays per genre:")

    genre_list = []

    for genre_key in genre_plays:
        genre_list.append([genre_plays[genre_key], genre_names[genre_key]])

    genre_list.sort(reverse=True)

    for item in genre_list:
        lines.append("  " + item[1] + ": " + str(item[0]))

    return lines


# MAIN FUNCTION: display the listening summary on the screen
def generate_summary():

    print("\n===== LISTENING SUMMARY =====")

    lines = build_summary()

    # If the summary could not be created, build_summary() already
    # printed the reason, so we just go back to the main menu.
    if lines is None:
        return

    for line in lines:
        print(line)


# Run this file directly to test the function.
# (This block is ignored when the file is imported or merged into main.py)
if __name__ == "__main__":
    generate_summary()