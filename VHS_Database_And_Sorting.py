from random import choice

movies = {"title": ["Back to the future","Silence of the lambs", "Friday the 13th", "The iron giant","Friday the 13th"], "year": [1985,1991,1981,1997,2009], "genre": ["Science fiction","Horror","Horror","Drama","Horror"],
          }
genres = ["Science fiction", "Horror", "Cult", "Drama"]
#At the beginning here I open the movies dictionary of lists and the genres list with a couple of default values.
#A big part of organizing so many movies is that you need to keep genres reasonably limited for ease of use in real life, which is the reason I include a list of them
#that needs to be edited. If the add tape function allowed you to add any specific genre before adding it to the genre list, it would become unmanageable quickly.
#Figuring out and limiting your genres will make having them represented on your physical shelves feasible.
def add_tape():
    """Adds a tape to the database"""
    print("What tape do you want to add? Enter title, genre, and release year.")
    title = input("Enter title:").capitalize()       #Asking for each required input of the dictionary entry
    genre = input("Enter genre:").capitalize()
    year = ""
    try:                                              #Using try and except to prevent string values being entered for year,
        year = int(input("Enter release year:"))      #and returning to the beginning of add_tape to retry.
    except ValueError:
        print("Invalid release year. Only numbers are accepted.")
        restart = input("Press enter to restart entry:")
        if restart == "":
            add_tape()
        return
    already_in_list = False                                    #This section gets the number of dictionary entries and
    number_of_movie_entries = len(movies["title"])             #loops through it that amount of times to look for an
    for entry in range(number_of_movie_entries):               #instance where both the title and year of the same index number
        if movies["title"][entry] == title and movies["year"][entry] == year:  # equal the entered title and year number. If
            already_in_list = True                                            # the value turns true, it prevents updating the movies dictionary.

    if genre not in genres:
        print("Genre not in list. Pick another or add new genre to list.") #Checks list of genres to see if entry is valid
        restart = input("Press enter to restart entry:")
        if restart == "":
            add_tape()
        return
    elif already_in_list == True:
        print("Film already in list. Enter another movie")  #Prevents entry from being made if already_in_list became True earlier
        restart = input("Press enter to restart entry:")
        if restart == "":
            add_tape()
    else:
        movies["title"].append(title)   #At this point, an entry should have been proven to not be a duplicate, use a genre
        movies["genre"].append(genre)   #in the list of genres, and use a year number that is an integer, and each item is
        movies["year"].append(year)    #then appended to its respective list within the movies dictionary.


        print("New tape added to the database!")
        input("Press enter to return to menu")

def remove_tape():
    """Removes a tape from the database"""
    print("What tape would you like to delete from the database? Enter a valid title and release year.")
    title = input("Enter title:").capitalize()    #Asks for input of only title and year because genre isn't necessary to identify entries
    year = ""
    try:
        year = int(input("Enter release year:"))                 #Again, catches non-int entries for year
    except ValueError:
        print("Invalid release year. Only numbers are accepted.")
        restart = input("Press enter to restart entry:")
        if restart == "":
            remove_tape()
        return
    number_of_movie_entries = len(movies["title"])
    index_num = 0
    film_found = False
    while index_num < number_of_movie_entries:                       #This is similar to the method I used in add_tape.
        if movies["title"][index_num] == title and movies["year"][index_num] == year:  #It again searches for a title and year entries that line up
          movies["title"].pop(index_num)                               #up on the same index (entry) number, then it uses .pop and the current
          movies["year"].pop(index_num)                                #value of index_num to remove title, year, and genre from that slot.
          movies["genre"].pop(index_num)
          print("Film successfully removed from the database!")
          film_found = True
          break                  #Once a matching entry is found, it updates film_found to true so that the next
        index_num += 1   #if statement doesn't execute.
                        #I had to include a break here, or else there'd be a index out of bounds error since using the pop function makes the
    if not film_found: #number of entries in the list different than in number_of_movie_entries
        print("Film not in list. Enter another tape to remove.") #If found_film stays false, it restarts remove_tape()
        restart = input("Press enter to restart entry:")
        if restart == "":
            remove_tape()
        return
    input("Press enter to return to menu")
def search_by_title():
    """Tells the user if a specific tape is in the database already"""
    print("Enter a title and release year to check if it is already in the database.")
    title = input("Enter title:").capitalize()
    year = ""
    try:
        year = int(input("Enter release year:"))      #Asks for a title and valid int year like in other sections
    except ValueError:
        print("Invalid release year. Only numbers are accepted.")
        restart = input("Press enter to restart entry:")
        if restart == "":
            search_by_title()
        return
    in_database = False
    number_of_movie_entries = len(movies["title"])
    for entry in range(number_of_movie_entries):
        if movies["title"][entry] == title and movies["year"][entry] == year: #Since this is simply searching for the title, it doesn't change any data
            in_database = True                                                #This also means I didn't have to worry about the index range changing.
            print("This title is in the database!")                          #So, it uses a for loop to iterate the number of movie entries and
            input("Press enter to return to menu")                           #will turn in_database to True once it finds a match.
    if in_database == False:
        print("This title is not yet in the database, feel free to add it.") #If after iterating through all of entries in_database is still false,
        input("Press enter to return to menu")                               #that means that an entry with a title and year matching what was input was not found.
def display_entire_collection():
    """Displays entire collection separated by genre"""
    number_of_movie_entries = len(movies["title"])
    listed_by_genre = {}
    #Before displaying the list, I need to sort it alphabetically and by genre. The issue with sorting the movies dictionary by title is that
    for entry in range(number_of_movie_entries): #the other lists in the correlated keys stay in the same index number. To fix this I first populate
        genre = movies["genre"][entry]           #another dictionary that holds one of each genre and movie titles and years combined under each genre.
        title_year = movies["title"][entry]+","+str(movies["year"][entry]) #This is meant to keep the two positioned together and account for "same title, different year" entries.
        if genre not in listed_by_genre:
            listed_by_genre[genre] = [] #Each iteration checks if the current genre is already in the list. If it's not, it
                                         #creates a slot in listed_by_genre called the current genre with an empty list attached.
        listed_by_genre[genre].append(title_year)

    for genre in listed_by_genre:  #Another issue with sorting from the original movies dictionary was it causing titles to appear outside of their respective
        listed_by_genre[genre].sort() #genre heading. Sorting by each genre list individually in each iteration of this for loop makes sure that
                                      #every title_year is attached to its associated genre
    for genre in listed_by_genre:
        print(f"------{genre}------") #On the initial loop is the genre heading, and I included dashed lines to distinguish it.
        for title_year in listed_by_genre[genre]: #The nested loop iterates through each genre and prints all title years for each
            print(title_year)                    #before moving to the next genre.

    input("Press enter to return to menu")
def display_genre_and_year():
    """Allows you to see all films in a specified year in a specified genre or a list of films in a genre alphabetically sorted"""
    display_genre = input("Enter a genre to display all tapes in:").capitalize() #First, input a genre in the list to display
    single_genre_alph = [] #This will be a list of all films in a genre sorted alphabetically
    films_in_one_year = [] #This will be a list of all films in a genre that share the same release year.
    number_of_movie_entries = len(movies["title"])

    if display_genre not in genres:
        print("Genre not in database, please enter another one.") #This first section will catch if the entered genre is in the list
        display_genre_and_year()
        return
    else:
        choice = ""
        try:
            choice = int(input("Would you like to sort by year or alphabetically? Enter 0 for alphabetically or 1 for year:"))#Once a valid genre is entered,
        except ValueError:                                                                                    #the user chooses between 0 and 1 (alphabetical or year), and it checks for a valid int.
            print("Invalid option. Please enter either 0 for alphabetical sorting or 1 for sorting by year:")
            display_genre_and_year()
            return
        if choice == 0:
            for entry in range(number_of_movie_entries): #If they choose 0, the movies database is iterated and each entry in that genre
                if movies["genre"][entry] == display_genre: #is appended to the singe_genre_alph list as one entry separated by a comma.
                    single_genre_alph.append(movies["title"][entry]+","+str(movies["year"][entry])) #Essentially, the title and year are combined since this is for display purposes only.

        single_genre_alph.sort() #Here's where the list is alphabetically sorted.
        print(f"------{display_genre}------") #I add the genre name here with some additional dashes just so it stands out from each entry better.
        for title_year in single_genre_alph: #Finally, this for loop goes through the list and prints one entry per line.
            print(title_year)
        valid_year = False
        if choice == 1:
            display_year = ""
            try:
                display_year = int(input("From what year would you like to see films in this genre? Enter a year:"))
            except ValueError:
                print("Invalid option. Please enter a valid numerical year.") #Checks for valid int display year
            for entry in range(number_of_movie_entries): #
                if movies["year"][entry] == display_year and movies["genre"][entry] == display_genre:
                    films_in_one_year.append(movies["title"][entry])
                    valid_year = True
            if valid_year:                                       #Essentially the same as the previous option, but it's searching for all instances
                films_in_one_year.sort()                                   #of the entered year and genre and only listing the title.
                print(f"--All-{display_genre}-films-from-{display_year}--")#I included the searched genre and year here since listing the year
                for entry in films_in_one_year:   #along side each movie title would be redundant.
                    print(entry)
            else:
                input("No movies of that year exist. Press enter to try again.")
                display_genre_and_year()
                return
        input("Press enter to return to menu")
def display_genres():
    """Displays list of genres"""
    print("------Genres------") #I originally was not going to include this function since the information can be gained from the "display collection" function,
    genres.sort()      #but upon considering how important genre choices are to this working well I added it on so you can get a sorted look at
    for genre in genres: #all genres. I use .sort to begin with, then a for loop to print the genres list line by line.
        print(genre)
    input("Press enter to return to menu")
def add_genre():
    """Adds new genre to the database"""
    new_genre = input("Enter a new genre to the database:").capitalize()
    number_of_genres = len(genres) #Length of the genres list this time instead of movie entries.
    for entry in range(number_of_genres):
        if genres[entry] == new_genre:
            print("Genre is already in the database. Enter a different one.") #Iterates genres to see if the proposed genre already exists.
            restart = input("Press enter to restart entry:")
            if restart == "":
                add_genre()
            return
    genres.append(new_genre) #Since genres can be any valid string, I can simply append it to the end of the list after checking if it already exists.
    print("New genre successfully added to the database!")
    input("Press enter to return to menu")

def remove_genre():
    """Removes a genre from the database"""
    minus_genre = input("Enter a genre to remove from the database (note:all existing films in this genre will be deleted):").capitalize()
    genre_valid = False
    number_of_genres = len(genres)
    film_index = 0
    for entry in range(number_of_genres):
        if genres[entry] == minus_genre:
            genre_valid = True  #Iterates the genres list to find the entered minus_genre. If found it will pop the entry
            genres.pop(entry)
            while film_index < len(movies["title"]):  #I realized that it was possible to remove a genre from the list while keeping associated movies in the database.
                if movies["genre"][film_index] == minus_genre: #To stop that, I need to use the pop function on each entry where the entered genre is found.
                    movies["title"].pop(film_index)
                    movies["year"].pop(film_index)
                    movies["genre"].pop(film_index)
                else:                              #Since popping the entries decreases the index by 1 every time, I only increase the film_index when
                    film_index += 1          #the entry is found to not contain the removed genre. This stops it from increasing by 1 on entries it pops and prevents an out of index error.
            print("Genre and associated films successfully removed from the database!")
            input("Press enter to return to menu")
            break #Similar to last time, the break here prevents an out of bounds error
    if genre_valid == False:
        print("Genre could not be removed as it is not in the database.")
        input("Press enter to retry")
        remove_genre()
        return

def save_database():
    """Saves movies dictionary and genres list to movies.csv and genres.csv respectively"""
    import csv
    titles = [] #Here I separate the lists inside the movies dictionary to standalone lists.
    years = []
    local_genres = [] #This one I called local_genres since the genre list already exists as its own separate thing.
    number_of_movie_entries = len(movies["title"])


    for entry in range(number_of_movie_entries):
        titles.append(movies["title"][entry]) #Since all three items are represented on the same index, I can itterate and add them
        years.append(movies["year"][entry]) #to those empty lists I created.
        local_genres.append(movies["genre"][entry])

    with open("movies.csv", "w", newline="") as opened_file:
        writer = csv.writer(opened_file)
        writer.writerow(["title", "year", "genre"]) #This writes title, year, and genre to the top of the .csv file separted by commas.

        for entry in range(number_of_movie_entries):
            writer.writerow([titles[entry], years[entry], local_genres[entry]]) #This uses the number_of_movie_entries again
                                                                 #to write each title,year,and genre on its own line.
    with open("genres.csv", "w", newline="") as opened_file:
        writer = csv.writer(opened_file)      #This writes the genre list to its own .csv file with each entry written on its own line.
        for genre in genres:
            writer.writerow([genre])


    print("Database successfully saved!")
    input("Press enter to return to menu")

def load_database():
    """Loads movies.csv and genres.csv into the movies dictionary and genres list"""
    import csv
    for key in movies:     #To avoid deleting the keys used in my movies dictionary, I iterated through each one to
        movies[key] = [] #set it blank.
    with open("movies.csv", "r", newline="") as opened_file:
        reader = csv.DictReader(opened_file) #This part uses dict reader to go through every row to pick out every key entry
        for row in reader: #and add it into each key in the movies dictionary.
            for key in movies:
                if key == "year":
                    movies[key].append(int(row[key]))
                else:
                    movies[key].append(row[key])
    genres.clear() #Like movies, I first clear genres.
    with open("genres.csv", "r", newline="") as opened_file:
        reader = csv.reader(opened_file) #Since the genres are separated by line, I used .append(row[0] to read in the first
        for row in reader: # and only column of rows to the list.
            genres.append(row[0])

    print("Previous database successfully loaded in!")
    input("Press enter to return to menu")
def quit():
    """Closes the program"""
    print("Thank you for using this app! Goodbye!") #quit just uses printed message.


#Below is the main menu of the application. I tried to keep each entry short but descriptive so that it's clear what each one does
#without being difficult to understand. In total I found that having these 11 functions is about the perfect number for the
#scope of this project. I believe that "Display all genres" and "quit" are the only ones I didn't mention on the proposal.
user_command = ""
while user_command != 11:
    print("Hello, and welcome to VHS Database and Sorting! What would you like me to do for you?")
    print("1) Add a new tape to the database")
    print("2) Remove a tape from the database")
    print("3) Search for a tape already in the database")
    print("4) Display your full VHS collection")
    print("5) Display all tapes in a specific genre by year")
    print("6) Display all genres")
    print("7) Add a genre to the database")
    print("8) Remove a genre from the database")
    print("9) Save your database")
    print("10) Load your database")
    print("11) Quit")
    user_command = ""
    try:
       user_command = int(input("Enter a command number 1-11: ")) #Catches int read errors.
    except ValueError:
        print("Sorry! Only numbers are accepted. Try again.")
    if user_command == 1:          #The rest of this section simply calls each function depending on the number the user inputs.
        add_tape()
    elif user_command == 2:
        remove_tape()
    elif user_command == 3:
        search_by_title()
    elif user_command == 4:
        display_entire_collection()
    elif user_command == 5:
        display_genre_and_year()
    elif user_command == 6:
        display_genres()
    elif user_command == 7:
        add_genre()
    elif user_command == 8:
        remove_genre()
    elif user_command == 9:
        save_database()
    elif user_command == 10:
        load_database()
    elif user_command == 11:
        quit()
