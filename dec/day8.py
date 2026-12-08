def convert_to_kgs(lbs):
    kg = round(lbs*0.453592, 2)
    pound_unit = "pound" if lbs == 1 else "pounds"
    kg_unit = "kilogram" if kg == 1 else "kilograms"
    return f"{lbs} {pound_unit} equals {kg:.2f} {kg_unit}."
