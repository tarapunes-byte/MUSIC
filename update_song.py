
#UPDATE SONG FUNCTION

def update_song(song_id):
    songs = []
    try:
        with open("songs.txt", "r") as file:
            for line in file:
                data = line.strip().split(" | ")
                songs.append(data)
    except FileNotFoundError:
        print("Error: songs.txt file not found. Return to main menu.")
        return
    
    for song in songs:
        #searching songs list to find song with the matching song_id
        if song[0] == song_id:
            new_title = input("Please enter the new title:")
            new_artist = input("Please enter the artist:")
            new_genre = input("Please enter the genre:")
            new_playlist = input("Please enter the playlist:")

            #if old attributes are the same as the new show message saying no updates made to the song
            if new_title == song[1] and new_artist == song[2] and new_genre == song[3] and new_playlist == song[4] or new_title == "" and new_artist == "" and new_genre == "" and new_playlist == "": #should they be able to exit at any point or 
                return print(f'No changes have been made to the song {song}.')

            #if attributes are not empty enter new information
            if new_title != "":
                song[1] = new_title
            if new_artist != "":
                song[2] = new_artist
            if new_genre != "":
                song[3] = new_genre
            if new_playlist != "":    
                song[4] = new_playlist 

            #writing updated song in songs.txt
            with open("songs.txt", "w") as file:
                for updated_song in songs:
                    file.write(" | ".join(updated_song) + "\n")

            return print(f'This is the updated song {song}') 
        else:
            #if invalid song ID/empty input show error message
            print(f'Invalid song ID. Please try again.')
            return update_song(input("Enter the song ID of the song you want to update:"))


print("1. Update a song\n2. Delete a song\n3. Exit")
select = input("Select an option:") #If update a song option is selected, display the songs.
print(select) 

 #when the user selects Update a song, display the songs, and prompt user to write the song ID #prompt the user to try again if song ID does not exist or wrong format
if select == "Update a song":
    songs = []
    with open("songs.txt", "r") as file:
        for line in file:
            data = line.strip().split(" | ") 
            songs.append(data)
            print(f"song_ID: {data[0]}, title: {data[1]}, artist: {data[2]}, genre: {data[3]}, playlist_ID: {data[4]}")
    enter_song_id = input("Enter the song ID of the song you want to update:")
    update_song(enter_song_id)