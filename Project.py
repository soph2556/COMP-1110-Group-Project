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





def budget_split():
  """ Stores the name and each persons budget in a dictionary."""
  person_budget = {}
  amount_people = int(input("How many people are going to be in the trip? "))
  question = input("Will you be splitting the budget in equally? ").lower()
  
  total_budget = 0

  if question == "yes":
    for budgets in range(amount_people):
      name = input("What is your name? ")
      budget = float(input("What is your budget for the trip? "))
      person_budget[name] = budget
      total_budget = total_budget + budget

    print(f"The total budget is {total_budget}")
    return total_budget/amount_people
    
  else:
      for budgets in range(amount_people):
        name = input("What is your name? ")
        budget = float(input("What is your budget for the trip? "))

        person_budget[name] = budget
        print(f"{name} budget is {budget}")
      return person_budget
  
  result = budget_split()
  print(result)

import random
def food_picker():
    """ Stores user input and what cuisine they would like to eat and randomizes and decides which cuisine they should eat that day!"""
    amount_people = int(input("How many people are going to be in the trip? "))
    cuisine = [] # stores the user input.
    for food in range(amount_people):
        user_cuisine = input("What cuisine would you like to eat? ")
        cuisine.append(user_cuisine)
    random_food = random.randint(0, len(cuisine) - 1)
    food_winner = cuisine[random_food]
    return food_winner

food_winner = food()
print(f"You should eat {food_winner} food today!")


def flight_calcultor():
    """ Stores user input total flight hours and times and returns the total sum of flights and cost to the user """
    flight_amount = int(input("How many flights are you going to do? "))

    total_cost = 0 # stores the total cost of the flights
    total_hours = 0 # stores the total hours of all flights

# loops through each element
    for flight in range(flight_amount):

        hours = float(input("How long will the flight be? ")) # Asks the user over and over until all flights are entered and cost are entered
        cost = float(input("How much will the flight cost? "))
        total_cost = total_cost + cost
        total_hours = total_hours + hours
    return total_cost, total_hours

total_cost, total_hours = flight()

print(f"The total cost of your flight: {total_cost:.2f} and the total length of your flight combined: {total_hours} hours")
def test_budget_split():

  # 2 person budget split equally 

  person_budget = {"Lara": 500, "Katie": 700}
  total_budget = 1200
  per_person = 600

  assert person_budget == {"Lara": 500, "Katie": 700}
  assert len (person_budget) == 2

  total_budget = 700 + 500 / 2
  assert total_budget == 1200
  assert per_person == 600


  # 2 person unequal budget 

  person_budget = {"Lara": 500, "Katie": 700}
  total_budget = 500 + 700
  assert person_budget == {"Lara": 500, "Katie": 700} 
  assert len (person_budget) == 2


  test_budget_split()

  
