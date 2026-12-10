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
  
  departure = input("Enter the departure date (YYYY-MM-DD): ")
  #asks the user their departure date

  returning = input ("Enter the return date (YYYY-MM-DD): ")
  #asks the user their return date

  departure_date = datetime.strptime (departure, "%Y-%m-%d")
  #converts the string into a datetime object in the format of Y, M, D

  return_date = datetime.strptime (returning, "%Y-%m-%d")
  #converts the string into a datetime object in the format of Y, M, D

  days = (return_date - departure_date).days
  #subtracts the departure date from the return date to get the total days

  return days
  #returns the length of the trip

# Makayla

def total_cost(flight_calculator, activities, food_picker, souvenirs_discount):
  """ This function calculates the total cost of the trip """

  activity_total = sum(activity["cost"] for activity in activities)
  #totals the costs of all activites

  total = (flight_calculator + activitity_total + food_picker + souvenirs_discount)

  return total
  #returns the total cost of the trip

# Stephanie's functions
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
def continents_desire(continent):

  """ This function will tell which continent the user wants to visit """
  continents = list(continent_countries.keys())
  continent = continent.strip().title()

  if continent in continents:
    return continent
  else:
      return None

# Create and show the country list
def add_country_list(continent, countries):
    if continent not in continent_countries:
        return []

    available_countries = continent_countries[continent]

    selected_countries = []

    if len(countries) < 1 or len(countries) > len(available_countries):
        return []

    for country in countries:
        country = country.strip().title()

        if country in available_countries and country not in selected_countries:
            selected_countries.append(country)

    return selected_countries


# Main program: collect traveller's answers
continent = ""

while continent is None or continent == "":
    answer = input("Which continent would you like to visit? ")
    continent = continents_desire(answer)

    if continent is None:
        print("Invalid answer! Try another continent.")

print("You have chosen:", continent)

available = continent_countries[continent]

if not available:
    print("There are no countries available to visit in this continent.")
else:
    number = int(input(
        f"How many countries would you like to visit? (1-{len(available)}): "
    ))

    while number < 1 or number > len(available):
        print("Invalid number!")
        number = int(input("Please enter a valid number: "))

    countries_to_visit = []

    while len(countries_to_visit) < number:
        country = input("Enter a country: ").strip().title()

        if country in available:
            if country not in countries_to_visit:
                countries_to_visit.append(country)
                print(country, "has been added to your list!")
            else:
                print("You have already added this country!")
        else:
            print("This country does not belong to", continent)

    print("\n========== YOUR TRAVEL PLAN ==========")
    print("Selected continent:", continent)

    for i, country in enumerate(countries_to_visit, start=1):
        print(i, ".", country)

    print("Total countries:", len(countries_to_visit))
    print("======================================")
  

# Calculate souvenir discounts
def souvenirs_discount(quantity):
  """ This function will add and calculate how many souvenirs the user wants to buy and the discount depending of the quantity """

  if quantity <= 0:
      print("Please enter a quantity greater than zero.")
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
quantity = int(input("How many souvenirs are you buying --> "))
souvenirs_discount(quantity)

# Lara Maclang's functions

def budget_split():
  """ Stores the name and each persons budget in a dictionary."""
  person_budget = {}
  amount_people = int(input("How many people are going to be in the trip? "))
  question = input("Will you be splitting the budget in equally? ").lower()
  
  total_budget = 0

  if amount_people <= 0:
    print("Invalid, enter a number greater than zero.")
    return 0 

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

# Lara Maclang's functions
import random
def food_picker():
    """ Stores user input and what cuisine they would like to eat and randomizes and decides which cuisine they should eat that day!"""
    amount_people = int(input("How many people are going to be in the trip? "))
    cuisine = [] # stores the user input.

  if amount_people <= 0:
    print("Invalid please enter a valid number.")
    for food in range(amount_people):
        user_cuisine = input("What cuisine would you like to eat? ")
        cuisine.append(user_cuisine)
      
    random_food = random.randint(0, len(cuisine) - 1)
    food_winner = cuisine[random_food]
    return food_winner

food_winner = food_picker()
print(f"You should eat {food_winner} food today!")

print(food_winner)

# Lara Maclang's functions

def flight_calculator():
    """ Stores user input total flight hours and times and returns the total sum of flights and cost to the user """
    flight_amount = int(input("How many flights are you going to do? "))

    total_cost = 0 # stores the total cost of the flights
    total_hours = 0 # stores the total hours of all flights

# loops through each element
    for flight in range(flight_amount):

        hours = float(input("How long will the flight be? ")) # Asks the user over and over until all flights are entered and cost are entered
        cost = float(input("How much will the flight cost? ")) # Same with the costs. 
        total_cost = total_cost + cost
        total_hours = total_hours + hours
    return total_cost, total_hours

print(f"The total cost of your flight: {total_cost:.2f} and the total length of your flight combined: {total_hours} hours")

flight = flight_calculator()

print(flight)

  
