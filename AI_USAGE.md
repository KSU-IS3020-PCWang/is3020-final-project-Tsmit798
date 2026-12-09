# AI Improvement Record

## Original Development

When developing the original application, the first thing I did was layout a basic overview of my project. I knew I needed
a way of storing films (titles,release years, and genres) so I first made a dictionary of lists with each of these three
attributes as the keys. Separately, I created a list of genres so that I could limit what can be a valid genre so that 
the user does not unintentionally create several subgenres or off shoots, which is important since this application is
for organization specifically and space is limited. I then made a section for each of my 10 intended functions (later on 
I added another). After this, I built the main user menu, where each function is tied to a number with a text description
so that the user has an idea of what it does. I take in the user_command in the form of a number, and then if that number is
entered into the terminal it runs the associated function. This is all in a while loop that repeated until the quit function (11)
is called, so each time a function is done, it will reset to the main menu. 

I then worked through each function, testing
as I went and trying to account for everything I could think of. In sections where text strings can be entered, I use
.capitalize on the input to unify all text in the database so that it can be properly sorted and it accounts for inconsistent
case. In situations where the user must enter a title or genre in the system to proceed, I place error messages and let them
retry. Integers must be valid integers as well, and if one is entered that doesn't tie into a command that will also be mentioned.
Throughout the project, my main method of accessing data in the dictionary of lists was relying on each movie entry's data
to be in the same index number as its associated data. I had to account for this and make sure that index numbers remained
consistent, such as when using the .pop method to pull out data. 

I relied on if statements for menu navigation throughout, and heavily on for loops combined with if statements to do
actions that I needed iterated on every entry. For example, the add tape function checks through all entries until it
possibly finds that an entered associated film name and release year are already in the database, prompting the function to
restart.

As I completed each function, I would try and test other previous functions alongside just to see if anything caused
improper storage of the data or any index out of bounds errors. Eventually, I finished the last function and then had to correct some
issues that I found after playing with the application extensively.
## AI Tools Used

I used the Claude.ai tool.

## Improvements Requested

I asked it to suggest general improvements to the application.

## Changes Accepted


1. The first major change fixes a glitch I missed in the remove tape function. With this function, when I was at the end
of the project, I realized that I didn't account for an index out of bounds error caused by .pop. To keep the "index_num" value
less than the number_of_movie_entries value in the while loop, I meant to add on a break to the if statement to stop an out
of bounds error. I accidentally put it outside of the if statement which meant the loop always end on 0, which I must not
have caught because I was only tested it on a movie on index 0. This change was necessary to the basic function here, and
what I intended to do originally.
2. The next change was with the loading function. The issue is that as I'm appending each key of the movies dictionary,
it reads in the release year as a string. Claude suggested appending each key entry that's read in to an int if key == "year",
and else keep do it as a string. This fixes the issue and makes it so there's no attribute type descrepency, which is why I accepted it.
3. This fix was simple yet important. I left out the print statement for my "Genre is already in the database" error message in add_genre,
so I simply added that on.
4. Option 1 on "Display all tapes in a specific genre by year" was unintentionally showing films in other genres of the same year.
I changed the if statement to also make sure the input genre (display_genre) matches the one in the genre key. I accepted this one because
it is a blatant functionality error.
5. My "remove_genre" function deletes all films associated with that genre for consistency, but there is no textual
alert to the user. I agree that this should be mentioned, so I added this change. I simply added a note in parentheses on that
function.
6. Recursion issue: as I call functions after an invalid input, it indirectly causes an issue where if the user incorrectly
entered something, the function will continue to run once more at the same time you restart the function. This causes "press enter to return to menu"
to appear several times. Claude suggested using "return" to end that instance of the function after it shows the error the first time, which I feel
is a necessary bug to address.
## Changes Rejected or Revised


1. Claude suggested using a list of dictionaries, but ultimately I decided to stick with the dictionary of lists to
maintain the original logic that I built my project on. In the late stages of development, I thought about it for a while
and eventually realized that this was the mistake I made and why I felt like I had to put a lot of effort into preventing indexing
errors and stopping data from losing its correct placement. Ultimately, I decided that if it works, I'd prefer to keep it
this way since the entire progression of the project from the very beginning was based on this. Beyond that, though, I 
feel like doing it in this way forced me into having to come up with solutions to problems that I would not have run into
otherwise, and as a result I think I've taken a lot of away from this experience. For that reason, I feel compelled to 
stay true to how I originally structured the database.
2. In the "display_genres" function, I sort the main genres list alphabetically. Claude suggested not doing this,
however because genres is essentially just a list for gatekeeping genre entries, there is no instance where it needs
to be in a given order.
3. Beyond this, it suggested adding additional field names like shelf location or a "watched" tracker, but I felt this was
out of the scope of my project.
## What I Learned


The most important lesson I learned here was that when testing code, I need to try a lot more scenarios than I did. It
felt like I was testing out every aspect of each tool for issues, but there were some simple scenarios I missed that the
AI was able to catch. On that note, this makes me feel like AI is useful to troubleshooting code in general. 
With that said, I think it is important to note that whether a suggested change is worth it or
not is at the end of the day best left up to the developer. Could I have included some of the additional functionality that was suggested?
Sure, but I think with something like this keeping it trimmed down to the functions required for basic usability is for the best.
