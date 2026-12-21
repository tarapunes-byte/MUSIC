
#DELETE SONG FUNCTION

def delete_song(song_id):
    songs = []
    listening_record = []

    try:
        with open("songs.txt", "r") as file:
            for line in file:
                data = line.strip().split(" | ")
                songs.append(data)

                try:
                    with open("listening.txt", "r") as file:
                        for line in file:
                            data = line.strip().split(" | ")
                            listening_record.append(data)
                except FileNotFoundError:
                    print("Error: listening.txt file not found. Return to main menu.")
                    return
                
    except FileNotFoundError:
            print("Error: songs.txt file not found. Return to main menu.")
            return

    #searching songs list to find song with the matching song_id

    for song in songs:
        if song[0] == song_id:
            confirm = (input(f"Are you sure you want to delete the song {song[1]}? (yes/no):"))
            while True:
                
                #removing song from songs list
                if confirm == "yes" or confirm == "Yes" or confirm == "YES":
                    songs.remove(song)

                    #searching listening_record list to find song with the matching song_id
                    for listening in listening_record:
                        if listening[0] == song_id:
                            #removing song from listening_record list
                            listening_record.remove(listening)

                    #writing remaining songs in songs.txt
                    with open("songs.txt", "w") as file:
                        for remaining_song in songs:
                            file.write(" | ".join(remaining_song) + "\n")

                    #writing remaining listening records in listening.txt
                    with open("listening.txt", "w") as file:
                        for remaining_record in listening_record:
                            file.write(" | ".join(remaining_record) + "\n")

                    return print(f'This is the deleted song {song}') #should it display remaining songs

                #if user does not confirm return to main menu
                elif confirm == "no" or confirm == "No" or confirm == "NO":
                    print("Returning to main menu...")
                    break

                else:
                    print(f'Invalid user input. Please pick between yes/no.')
                    confirm = (input(f"Are you sure you want to delete the song {song[1]}? (yes/no):"))

        #if invalid song ID/empty input show error message
        else:
            print(f'Invalid song ID. Please try again.') #error handling
            return delete_song(input("Enter the song ID of the song you want to delete:"))

print("1. Update a song\n2. Delete a song\n3. Exit")
select = input("Select an option:") #If update a song option is selected, display the songs.
print(select) 

if select == "Delete a song":
    songs = []

    #reading song.txt to display the existing songs
    with open("songs.txt", "r") as file:
        for line in file:
            data = line.strip().split(" | ") 
            songs.append(data)
            print(f"song_ID: {data[0]}, title: {data[1]}, artist: {data[2]}, genre: {data[3]}, playlist_ID: {data[4]}")

    delete_song_id = input("Enter the song ID of the song you want to delete:")
    delete_song(delete_song_id)