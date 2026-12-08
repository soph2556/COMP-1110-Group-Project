# Trip Itinerary

#### Interactive app: https://ai.studio/apps/b68355e6-0202-4d17-81d0-93f8def88b1b
#### Team: Stephanie Silva, Lara Maclang, Makayla Miller - COMP 1110, Fall 2026
#### Repository: https://github.com/soph2556/COMP-1110-Group-Project 


## Description

Interactive app to help organize a trip itenerary in order to make trip planning easier, organized, and fun! Interactive app using the fucntions is used by Google AI studio: https://ai.studio/apps/b68355e6-0202-4d17-81d0-93f8def88b1b 

## The files

Project.py and Test_project.py, no external txt files ended up being used in the project 

## Design decisions
Makayla
1. This function allows for the user to add activities to the trip itinerary by first creating an empty list that will store the activities. A while loop is then created that uses input functions to ask the user for the activity name, cost, and day of the trip. This information is stored as a dictionary containing key-value pairs and added to the list using .append(). It contains an if statement that checks whether the user wants to add more activities and breaks the loop if they do not. A while loop is used because we do not know how many activities the user will want added to their itinerary, allowing them to enter as they wish until they decide they are finished. Finally, the function returns the completed list of activities. 

2. This function calculates the length of the trip in days by using the input function to collect the departure and return dates from the user. The datetime.strptime() function is used to convert the date string into datetime objects using the specified year-month-day format. The return date is then subtracted from the departure date, and .days extracts the difference in days. Lastly, the function returns the calculated number of days.

3. This functions calculates the total cost of the trip by first summing the costs of all the activities into one variable using sum(). It then adds the activity total to the other trip expenses including flights, food, and souvenirs, to calculate the overall trip cost. Finally, the function returns the total cost. 

Lara's Design Decision
1. The budget_split calculator uses a dictionary to store the person's name as the key and their budget as the value. All prompts are converted to the appropriate class type and the total budget is stored in a variable. If the user types that they will split their overall budget equally, as a trip expenses pool, it will average out what each person can spend on the trip; if they type anything else such as no, it will print out each person's individual budget. Both conditions look through the dictionary to access the accumulated budget.

2. Function food_picker uses import random, then uses function input(), of the amount of people in the trip and asks for the cuisine they would like to eat. The cuisine is stored in a list and a for loops is used to loop through the amount of people. Then using randint, it randomizes between whichever index it chooses to pick a cuisine winner. 

3. The flight_calculator function uses the built-in input function to ask the user the number of flights, the costs and each individual flight length. Since the answer is a type string, it gets converted to a class int and class float respectively in order to be a stored value and to be calculated. This uses a for loop that is based on the flight amount that is entered. The overall flight lenght and costs will be printed and returned. 

Stephanie
1. This dictionary stores continents as keys and their countries as values. A dictionary was used to organize the information and easily access countries based on the selected countries. Lists were used because each continent can have multiple countries. Also, the function checks whether the user's continent choice is valid. It uses .strip.title() to remove extra spaces and capitalize the answer. An if statement checks whether the continent exists and returns it if valid, otherwise it returns None.
   
2. The function creates a list of the selected countries. It checks whether the continent and number of countries are valid before using a (for) loop to check each country. The .append() function adds valid countries while preventing duplication. The main code for the countries and continents uses (while) loops to collect valid continents and countries choices. (if) statements prevent invalid or repeated selections. Finally, a loop displays the selected countries using enumerate() to number them.

3. This function calculates the souvenir cost and discount. If statements determine the discount based on quantity purchased. It then calculates and displays the original prices, discount, and final price before returning the final cost.

## How to run the tests

To run the test functions, open a terminal in the project folder and enter pytest test_project.py. To run our program, open the project folder in Python and run the project.py file. Depending on which function you use, several prompts (inputs) will pop up to store the information we prompted. 

## Known limitations

The limitations of our program is that it likely does not account for all of the expenses an individual will encounter on their trip such as accommodations and transportation, however the key expenditures are included. It is limited to only certain countries and will not work for individuals who are wanting to travel outside the predetermined list of locations. It is also limited to a single souvenir price as well as only specific food cuisines, which does not allow for individual preferences. Furthermore, errors may arise from incorrectly entered input as some functions use exact formats. Finally, the code also does not account for multicontinental, for example if you wanted to from North America to South America.


## Individual contributions
Makayla
1. Function add_activity(): adds a new activity to the itineary
2. Function trip_length(): calculates how many days the trip will be
3. Function total_cost(): calculates the total cost of the trip by adding all the expenses

Lara Maclang
1. Function flight_caluclator(): asks the user for input for flight hours for a round trip and returns and prints out the total of flights and total hours you are flying. 
2. Function food_picker(): takes everyone's answer from a food file of their favourite cuisine, stores it in a list and randomizes which cuisine they eat that day based on its index position.  
3. Function budget_split(): stores the name of the person their individual budget in a dictionary and the value is then split equall to return the the overall budget for the trip if they so choose. If not the name and the individual cost is returned instead. 

Stephanie
1. Function continents_desire(): allows the traveller to choose a continent they would like to visit and validates their selection
2. Function add_country_list(): allows the traveller to select countries within the chosen continent, validates the choices, and creates a personalized country list.
3. Function souvenirs_discount(): calculates the total cost of souvenirs and applies a discount depending on the quantity purchased.     

## Sources

This program used the coarse lecture notes and the provided website https://www.py4e.com/html3/ for additional coding information.
