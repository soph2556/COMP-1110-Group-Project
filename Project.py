def add_activity():
""" This function allows the user to add activities to the trip itinerary """


 activities = [] #creates an empty list that will store the activties


 while True:


   activity = input("Enter the name of your activity: ")
   #asks the user for the name of the activity


   cost = float(input("Enter the cost of your chosen activity: $"))
   #asks the user the cost of the activity as a float


   day = int(input("On what day of the trip will this occur?"))
   #asks the user what day of the trip this will take place as an integar


   activities.append({"name": activity, "cost": cost, "day": day})
   #stores the information given by the user


   add_more = input("Would you like to add another activity? yes or no:")
   #asks the user if they would like to add another activity


   if add_more.lower() != "yes":
     break


return activities
#returns the completed list of activities


def test_add_activity():
 """ This function test the add_activity function """


   Result = add_activity()


 assert result == [{"name": "Safari", "cost": 150.0, "day": 1}]

