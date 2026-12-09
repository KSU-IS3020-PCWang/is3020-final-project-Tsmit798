# IS 3020 Final Project

## Student and Project Information

- Student name:Tyler Smith
- GitHub username:Tsmit798
- Project title:VHS Database and Sorting
- Application purpose:To keep track of, search, and organize a collection of VHS tapes.

## How to Run the Application


This application was developed for Python version 3.14.7. Running the application requires the use of
VHS_Database_And_Sorting.py, but should not require the use of genres.csv or movies.csv since they will be generated
when saving the database. To start the app, open the indicated .py file in a development environment and click "run."
Navigating the app will be done via the terminal, and all commands should be entered as instructed there.
## Major Features
1. Add a new tape- this allows the user to submit a film title, release year, and genre to the database if the genre is
in the list and a film with the same title and year are not there.
2. Remove a tape- this allows the user to remove a tape by inputting a title and year, if the tape is in the database
3. Search for a tape already in the database-locates a film by title and year if it is in the database and tells the user
whether it is or is not.
4. Display the full collection of tapes-This displays the current database of tapes, showing titles and release years 
separated by genres
5. Display tapes in a specific year by genre-This displays all titles in the same genre that were released in the same year, or
displays all titles in one genre regardless of year.
6. Display all genres - Displays the current list of genres sorted alphabetically
7. Add a genre - Adds a genre to the list of genres.
8. Remove a genre - Removes a genre from the list of genres.
9. Save database - Saves the database into movies.csv and genres.csv.
10. Load database - Loads the database from movies.csv and genres.csv.
11. Quit - Ends the program.


## Python Concepts Used


To begin with, each of the 11 menu options that the user can choose is calling its own specific function, and I frequently
call the functions to restart them after error messages display.
As for collections, my entire database is based on two major ones: the movies dictionary of lists and the genre list, and
I frequently offload this data into separate lists inside of functions to avoid modifying their contents using loops. Additionally,
every function except for the quit function utilizes for or while loops in some form. These are used several times when searching for an item
in the database, printing and reading information in the database, and adding data to temporary lists as mentioned before. In a lot of circumstances,
data is being iterated on until a certain conditional is met, such as "if movies["title"][entry] == title and movies["year"][entry] == year" to mark
"in_database" to true and end the search for a film title. If the entire database loops through without finding a match to that, it will let the user know
that the movie is not in the database yet. Additionally, conditionals are what my entire menu system is built on. I will take in a choice and then if it
matches that integer, that function will execute. 
As for file persistence, I used csv files to read and write my data. So long as the user saves the database, they can successfully load
it even after the program has been closed.
For exception handling, for each section that the user can input information, I tried to account for all of the scenarios where the user
enters an invalid collection of key presses, as well as do what I could to prevent inconsistencies and incorrect information entry. If you type in an integer
that does not correlate to a command, it will throw and error and let you retry for example. As well as this, I used the .capitalize method
to prevent case errors that would cause duplicate entries and improper sorting in certain areas. I will also let the user know
when something they are inputting cannot be used, such as trying to add a film that is already in the list or trying to remove a film
that is not in the list.
## Data Files

Movies.csv holds the movies dictionary of lists and includes the key fields "title," "year," and "genre." Genres.csv holds
the list of valid genres. Both of these files are used in the saving and loading functions.

## Testing Summary


-Only 1-11 are accepted on the main menu, anything else entered asks for a valid input.
-Movie titles and genres throughout the project can be entered with any case
-For each menu option, I have input several incorrect scenarios to see if it causes any issues with the program functioning.
-Menu option 1: Invalid genre entries are called out, as well as titles that already exist in the database. Non-numeric release
years are also caught. 
-Menu option 2: Film with matching title and year not in the list can't be removed. Non-numeric year is not accepted. Both reset
the function.
-Menu option 3: The only invalid entry here is not putting an int in the year, and it is handled.
-Menu option 4: This does not accept user input so it cannot fail from that. I have tried using loaded in data and recently added
data and it displays correctly every time I have tested it.
-Menu option 5: Invalid genres were tested and caught, and as well as invalid year entries and menu options not being int. Discovered an issue
where entering a year that was not in the database could still display it, so I added the "valid_year" attribute to let the user know it is not
in the database.
-Menu option 6: Simply displays a list, no indexing error seem possible in my testing.
-Menu option 7: Any genre can be entered unless it is already in the database, and it tells the user if it is.
-Menu option 8: Any genre entered that is not in the database will not be accepted, and it asks the user to re-enter it.
-Menu option 9: Successfully saves and overwrites existing movies.csv and genres.csv files.
-Menu option 10: Successfully loads in and overwrites data currently in the database with that of what is on file.
-Menu option 11: Successfully closes the application and plays the exit message with no errors.
## AI Use


The most important changes suggested by AI that I implemented:
1. Incorrect placement of break creating an index out of bounds error in the remove_tape function.
2. Fixed my load function putting in the year as a string when it should have been an integer
3. Display all tapes in a specific genre by year was adding tapes from other genres that were released the specified
year, fixed with adding a check for genre in addition to year on the if statement in the loop
4. Addressed a recursion issue where functions were continuing to run after they were restarted. This was an accross the board change
where I added a return after my recurssive calls to functions.