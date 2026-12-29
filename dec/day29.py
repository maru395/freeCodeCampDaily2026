def fuel_to_add(current_gallons, required_liters):
    gallon = current_gallons
    while gallon * 3.78541 <= required_liters:
        gallon += 1
    return gallon - current_gallons
