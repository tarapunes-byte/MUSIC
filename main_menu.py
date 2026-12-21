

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

            print("\nUpdate Song function is not connected yet.")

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
