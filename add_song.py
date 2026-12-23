def add_song():

    print("\n===== ADD NEW SONG =====")

    # Read all the existing songs
    songs = []

    file = open("songs.txt", "r")

    for line in file:
        details = line.strip().split(" | ")
        if len(details) == 5:
            songs.append(details)

    file.close()

    # Read all the existing playlists
    playlists = []

    file = open("playlists.txt", "r")

    for line in file:
        details = line.strip().split(" | ")
        if len(details) == 3:
            playlists.append(details)

    file.close()

    # Enter the Song ID
    valid = False

    while valid == False:
        song_id = input("Enter Song ID (e.g. S021): ").strip()

        if len(song_id) != 4 or song_id[0] != "S" or not song_id[1:].isdigit():
            print("Invalid Song ID! Please follow the format (S001).")

        else:
            duplicate = False

            for song in songs:
                if song[0] == song_id:
                    duplicate = True

            if duplicate == True:
                print("Song ID already exists! Please try again.")
            else:
                valid = True

    # Enter Song Title
    valid = False

    while valid == False:
        title = input("Enter the Song Title: ").strip()

        if title == "":
            print("Song title cannot be empty!")
        else:
            valid = True

    # Enter Artist Name in charge of the song 
    valid = False

    while valid == False:
        artist = input("Enter Artist Name of the song: ").strip()

        if artist == "":
            print("Artist name cannot be empty!")
        else:
            valid = True

    # Enter Genre for the song 
    valid = False

    while valid == False:
        genre = input("Enter Genre of the song: ").strip()

        if genre == "":
            print("Genre of the song cannot be empty!")
        else:
            valid = True

    # Enter Playlist ID for each song
    valid = False

    while valid == False:
        playlist_id = input("Enter Playlist ID (e.g. P01): ").strip()

        if len(playlist_id) != 3 or playlist_id[0] != "P" or not playlist_id[1:].isdigit():
            print("Invalid Playlist ID! Please follow the format (P01).")

        else:
            playlist_exists = False

            for playlist in playlists:
                if playlist[0] == playlist_id:
                    playlist_exists = True

            if playlist_exists == False:
                print("Playlist does not exist! Please try again.")
            else:
                valid = True

    # Store the new song-related details
    new_song = [song_id, title, artist, genre, playlist_id]

    # Save each song into songs.txt
    file = open("songs.txt", "a")
    file.write(" | ".join(new_song) + "\n")
    file.close()

    # Create the initial listening record
    new_record = [song_id, "0", "0"]

    # Save each listening record into listening.txt
    file = open("listening.txt", "a")
    file.write(" | ".join(new_record) + "\n")
    file.close()

    # Display every success message
    print("\nSong", song_id, "added successfully!")
    print("Initial play count: 0")
    print("Initial rating: 0")

add_song()

