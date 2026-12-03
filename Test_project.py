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

  result = total_cost(flight, activities, food, souvenirs_discount)

  assert result == 2000
