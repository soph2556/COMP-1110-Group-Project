# Makayla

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

    add_more = input("Would you like to add another activity? yes or no: ")
    #asks the user if they would like to add another activity

    if add_more.lower() != "yes":
      break

    return activities
    #returns the completed list of activities

# Makayla
from datetime import datetime

def trip_length():
  """ This function calculates how long the trip will be """
  
  departure = input("Enter the departure date (YYY-MM-DD): ")
  #asks the user their departure date

  returning = input ("Enter the return date (YYY-MM-DD): ")
  #asks the user their return date

  departure_date = datetime.striptime (departure, "%Y-%m-%d")
  #converts the string into a datetime object in the format of Y, M, D

  return_date = datetime.striptime (returning, "%Y-%m-%d")
  #converts the string into a datetime object in the format of Y, M, D

  days = (return_date - departure_date).days
  #subtracts the departure date from the return date to get the total days

  return days
  #returns the length of the trip
