from rules import can_brew, brew_status

def test_can_brew_main_true(): # TC1
  # Arrange
  coffee_grams = 15
  water_temp = 90
  # Act
  result = can_brew(coffee_grams, water_temp)
  # Assert
  assert result is True 

def test_can_brew_main_false(): # TC2
  # Arrange
  coffee_grams = 14
  water_temp = 90
  # Act
  result = can_brew(coffee_grams, water_temp)
  # Assert
  assert result is False

def test_can_brew_special_flase(): # TC3
  # Arrange
  coffee_grams = 0
  water_temp = 95
  # Act
  result = can_brew(coffee_grams, water_temp)
  # Assert
  assert result is False

def test_brew_status_under_extracted():
    coffee_grams = 10
    water_temp = 90
    result = brew_status(coffee_grams, water_temp)
    assert result == "under-extracted"
