# Makayla

def test_add_activity():
  """ This function tests the add_activity function """

  result = add_activity()

  assert result == [{"Activity": "Safari", "Cost": 250.0, "Day": 1}]

# Makayla

def test_trip_length():
  """ This function tests the trip_length function """

  result = trip_length()

  assert result == 14

# Makayla

def test_total_cost():
  """ This function tests the total_cost function """

  flight = 800
  activities = [250, 200, 300]
  food = 400
  souvenirs = 100

  result = total_cost(flight_calculator, activities, food_picker, souvenirs_discount)

  assert result == 2000


# tests 

def test_flight_calculator():
  # For one flight
  cost = 700
  hours = 10
  total_cost = 700

  assert cost == 700
  assert hours == 10
  assert total_cost == 700

  # For multiple flights
  cost = 700 + 700
  hours = 10 + 10
  assert total_cost == 1400
  assert total_hours == 20
  # For zero flights 
  assert total_cost == 0 , "No flight were taken"
  assert total_hours == 0, "No total hours, since there are no flights"
  
test_flight_calculator()
print("Test Passed")


def test_food_picker():
  amount_people = 3 
  cuisine =  ["French", "Japanese", "Filipino"]

  assert amount_people == 3
  assert cuisine == ["French", "Japanese", "Filipino"] # Check that it matches the list that is entered 

  
  assert len(cuisine) == amount_people # checks the amount of people is the same length as the list

  assert len(cuisine) > 0 # checks if there is actual cuisine options stored by the user 
  
test_food_picker()
print("Test Passed")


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
print("Test passed")

# Stephanie
def test_continents_desire():

    # Test a valid continent
    result = continents_desire("Europe")
    assert result == "Europe"

    # Test another valid continent
    result = continents_desire("Africa")
    assert result == "Africa"

    # Test an invalid continent
    result = continents_desire("Atlantis")
    assert result == None

    print("Continents test passed!")

def test_add_country_list():
  
    # Test valid countries
  result = add_country_list("Europe", ["France", "Italy"])

  assert result == ["France", "Italy"]

    # Test countries from different continents
  result = add_country_list("Europe", ["France", "Japan"])

  assert result == ["France"]

    # Test duplicate countries
  result = add_country_list("Asia", ["Japan", "Japan", "China"])

  assert result == ["Japan", "China"]

    # Test invalid continent
  result = add_country_list("Atlantis", ["France"])

  assert result == []

    # Test empty country list
  result = add_country_list("Europe", [])

  assert result == []

  print("Country list test passed!")



test_continents_desire()
test_add_country_list()

print("All tests passed succesfully")

def test_souvenirs_discount():
    """This function tests the souvenirs_discount function"""

    quantity = 5

    result = souvenirs_discount(quantity)

    assert result == 22.50

    print("Test passed!")

test_souvenirs_discount()

  



