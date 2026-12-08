# Trip Itinerary

#### Interactive app:
#### Team: Stephanie Silva, Lara Maclang, Makayla Miller - COMP 1110, Fall 2026
#### Repository: 

## Description

Interactive app to help organize a trip itenerary in order to make trip planning easier, organized and fun!

## The files

Project.py
Test_project.py

## Design decisions
Makayla
1. This function allows for the user to add activities to the trip itinerary by first creating an empty dictionary as the information obtained from the user will consist of a key and a value. Next, a while loop was created that within uses the input functions asks the user about their activity and then stores that information as an object using .append. It contains an if statement that asks if more activities wants to be added and breaks the code if not. A while loop was used because we do not know how many activities the user will want added to their itinerary and it allows for them to do as many they wish until they decide they are done. Finally, the function returns the activities object so that all the provided information is saved.

2. This function calculates the length of the trip in days by using the input function to collect the departure and return date from the user. The datetime.strptime function is used to convert the string into a datetime object as it will return the string in the format of year, month, day. The return date is subtracted from the departure date using .days to get a returned answer in days. Lastly, the function returns the days object to save the information.

3. This functions calculates the entire cost of the trip by summing all activities into one object then adding it to the other objects which includes the flight, food, and souvenirs. The function returns the total object to save the information in the code.

## How to run it

## How to run the tests

## Known limitations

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
1. Function continents_desire(): allows the traveller to choose a continent they would like to visit and vilidates their selection
2. Function add_country_list(): allows the traveller to select countries within the chosen continent, validates the choices, and creates a personalized country list.
3. Function souvenirs_discount(): calculates the total cost of souvenirs and applies a discount depending on the quantity purchased.     

## Sources

