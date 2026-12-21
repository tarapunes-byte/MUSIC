#Function to log new listening activity (plays and rating) for an existing song
def log_listening():
    songs_file= "songs.txt"
    listening_file= "listening.txt"
    
    # Get song IDs from songs.txt
    valid_songs = []
    try:
        with open(songs_file, "r") as file:
            for line in file:
                line =line.strip()#remove spaces and newlines
                if line: 
                    parts=line.split(" | ")
                    valid_songs.append(parts[0])
    #stop instead of crashing if songs.txt is missing 
    except FileNotFoundError:
        print("Error:songs.txt not found. Check file location.")
        return

    # Read all existing records from listening.txt
    records = []
    try: 
        with open(listening_file, "r") as file:
            for line in file:
                line = line.strip()
                if line: 
                    parts=line.split(" | ")
                    records.append(parts)
    except FileNotFoundError:
        records = [] 

    # Asking for Song ID and return if not found in songs.txt
    song_id = input("Enter Song ID (eg S001): ")
    song_id=song_id.strip()
    if not song_id or song_id not in valid_songs:
        print("Error: Song ID", song_id, "not found.")
        return

    # Checking if the song already has a record in listening.txt
    found_record = None
    current_plays = 0  # Song doesnt have a record yet, so it starts at 0 plays
    for record in records:
        if record[0].upper() == song_id:
            found_record =record
            current_plays= int(record[1])
            break

    #Askinh for additional plays (whole number >= 1)
    while True:
        plays_input=input("Current plays for "+ song_id + " are "+ str(current_plays) + ". Enter additional plays: ")
        try:
            new_plays=int(plays_input)
            if new_plays < 1:
                print("Error: Additional plays must be a whole number of 1 atleast.")
            else:
                break
        except ValueError:
            print("Error: Invalid input. Please enter a whole number.")

    # Ask for a rating from 1 to 5
    while True:
        rating_input =input("Enter rating from 1 to 5: ")
        try:
            rating=int(rating_input)
            if rating < 1 or rating > 5:
                print("Error: Rating must be between 1 and 5 only.")
            else:
                break
        except ValueError:
            print("Error: Invalid input. You may only enter a whole number from 1 to 5.")

    # Updating existing record or else create a new one
    updated_plays = current_plays + new_plays
    if found_record is not None:
        found_record[1] =str(updated_plays)
        found_record[2] =str(rating)
    else:
        new_record=[song_id, str(updated_plays), str(rating)]
        records.append(new_record)

    #Save to listening.txt
    with open(listening_file, "w") as file:
        for record in records:
            file.write(" | ".join(record) + "\n")
    print("Success!", song_id, "has been updated -> Total plays:", updated_plays, "Rating:", rating, "/5")
