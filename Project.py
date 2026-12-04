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

# Makayla

def total_cost(flight, activities, food, souvenirs_discount):
  """ This function calculates the total cost of the trip """

  activity_total = sum(activites)
  #totals the costs of all activites

  total = (flight, activitity_total, food, souvenirs_discount)

  return total
  #returns the total cost of the trip

# Stephanie 
continent_countries = {
    "Africa": ["Ghana", "Egypt", "Morocco", "South Africa"],
    "Asia": ["Japan", "China", "Thailand", "India"],
    "Europe": ["France", "Italy", "Spain", "Germany"],
    "North America": ["Canada", "USA", "Mexico"],
    "South America": ["Brazil", "Panama", "Chile"],
    "Australia": ["Australia"],
    "Antarctica": []
}

# Choose a continent
def continents_desire():

  """ This function will tell which continent the user wants to visit """
  continents = list(continent_countries.keys())
  continent = ""

  while continent not in continents:
        continent = input("Which continent would you like to visit? ").title()

        if continent not in continents:
            print("Invalid answer! Try another continent.")
  print("You have chosen:", continent)
  return continent

# Create and show the country list
def add_country_list(continent):
  """ This function will add the desired countries to the a list """
  countries = []
    # how many countries are available
  available_countries = len(continent_countries[continent])

  number = int(input(f"How many countries would you like to visit? (1-{available_countries}): "))
    # validate the number of coutnries
  while number < 1 or number > available_countries:
        print("Invalid number! Please choose between 1 and", available_countries)

        number = int(input("How many countries would you like to "))

    # Ask the traveler to enter countries
  while len(countries) < number:
        country = input("Enter a country: ").strip().title()

        if country in continent_countries[continent]:
            if country not in countries:
                countries.append(country)
                print(country, "has been added to your list! ")

            else:
                print("You have already added this country!")
        else:
            print("This country does not belong to", continent)
            print("Please try another country.")
   # final travel plan
  print("\n========== YOUR TRAVEL PLAN ==========")
  print("Selected continent:", continent)

  print("\nCountries you want to visit:")

  for i in range(len(countries)):
        print(i + 1, ".", countries[i])

  print("\nTotal countries:", len(countries))
  print("======================================")

  return countries


# main program

continent = continents_desire()

countries = add_country_list(continent) 

# Calculate souvenir discounts
def souvenirs_discount():
  """ This function will add and calculate how many souvenirs the user wants to buy and the discount depending of the quantity """
  quantity = int(input("How many souvenirs are you buying? "))
if quantity <= 0:
  print(" Please enter a quantity greater than zero")
  return 0
  original_price = 5.00 * quantity
  if quantity >= 10:
    percent = 15
  elif quantity >= 5:
    percent = 10
  else:
    percent = 0
  discount = original_price * (percent / 100)
  final_price = original_price - discount

  print("\nNumber of souvernirs:",quantity)
  print(f"Original price: ${original_price:.2f}")
  print(f"Discount ({percent}%): ${discount:.2f}")
  print(f"Final price: ${final_price:.2f}")

  return final_price
total = souvenirs_discount()
print(f"Total: ${total:.2f}")
