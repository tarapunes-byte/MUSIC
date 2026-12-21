def display_playlist():
    # Step 1: Displat all the available playlist and collect valid Playlist_ID
    print("\nAvailable Playlist")
    valid_ID = []
    try:
        with open ("playlists.txt" , "r") as file:
            for line in file:
                if line.strip():  # Skip empty lines to avoid IndexError
                    data = line.strip().split(" | ")
                    print(f"ID: {data[0]}, Name: {data[1]}, Mood: {data[2]}")
                    valid_ID.append(data[0])
    except FileNotFoundError:
        print("Error: playlists.txt files not found. Return to main menu.")
        return
    
    # Step 2: Prompt user to select a Playlist_ID and check for empty playlists
    while True:
        target_ID = input("Please enter the Playlist ID to view or enter 0 to go back: ").strip().upper()
        if target_ID == '0':
            print("Return to main menu.")
            return
        elif target_ID in valid_ID:
            print(f"Success! You selected playlist: {target_ID}")
            break
        else:
            print("Error: Invalid Playlist ID! Please try again.")
            continue  # Ask user to enter the Playlist_ID again

    # Step 3: Search songs.txt for songs belonging to the selected playlist
    matched_song = []
    try:
        with open ("songs.txt" , "r") as file:
            for line in file:
                if line.strip():
                    data = line.strip().split(" | ")
                    if data[4] == target_ID:
                        # Place song's Title (data[1]) first for alphabetical sorting
                        matched_song.append([data[1], data[0], data[2], data[3]])
        # Check if the selected playlist has any songs
        if len(matched_song) == 0:
            print(f"Playlist {target_ID} is currently empty. No song to display. Return to main menu>")
            return
    except FileNotFoundError:
            print("Error: songs.txt files not found. Return to main menu.")
            return
    matched_song.sort() # Sort the matched songs alphabetically by title (A-Z)
    print(f"\nSong in playlist {target_ID}")

    # Step 4: Load play counts and ratings from listening.txt into a dictionary
    listening_data = {}
    with open ("listening.txt" , "r") as file:
        try:
            for line in file:
                if line.strip():
                    data = [item.strip() for item in line.split("|")]
                if len(data) >= 3:
                    listening_data[data[0]] = (data[1], data[2])
        except FileNotFoundError:
            print("Error: listening.txt files not found. Return to main menu.")
            return
                
    # Step 5: Display the simple table
    print(f"{'Title':<25} | {'ID':<6} | {'Artist':<20} | {'Genre':<20} | {'Plays':<6} | {'Rating'}")
    print("-" * 91)
    for song in matched_song:
        # Looks up plays and rating, default to "0" and "N/A" if the songs not played yet
        data[1], data[2] = listening_data.get(song[1], ("0", "N/A"))
        print(f"{song[0]:<25} | {song[1]:<6} | {song[2]:<20} | {song[3]:<20} | {data[1]:<6} | {data[2]}")

display_playlist()