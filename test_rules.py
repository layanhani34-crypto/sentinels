from rules import brew_status, can_brew


def test_can_brew_main_true():  # TC1
    # Arrange
    coffee_grams = 15
    water_temp = 90

    # Act
    result = can_brew(coffee_grams, water_temp)

    # Assert
    assert result is True


def test_can_brew_main_false():  # TC2
    # Arrange
    coffee_grams = 14
    water_temp = 90

    # Act
    result = can_brew(coffee_grams, water_temp)

    # Assert
    assert result is False


def test_can_brew_special_false():  # TC3
    # Arrange
    coffee_grams = 0
    water_temp = 95

    # Act
    result = can_brew(coffee_grams, water_temp)

    # Assert
    assert result is False


def test_brew_status_under_extracted():  # TC4
    # Arrange
    coffee_grams = 10
    brew_minutes = 0

    # Act
    result = brew_status(coffee_grams, brew_minutes)

    # Assert
    assert result == "under-extracted"
