def can_brew(coffee_grams: int, water_temp: int) -> bool:
    if coffee_grams <= 0 or water_temp <= 0:
        return False

    if coffee_grams >= 15 and water_temp >= 90:
        return True

    return False


def brew_status(coffee_grams: int, brew_minutes: int) -> str:
    if brew_minutes < 1 and coffee_grams < 15:
        return "under-extracted"

    return "ready"
