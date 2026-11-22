def scale_recipe(ingredients, scale):
    values = []

    for word in ingredients:
        parts = word.split(" ")

        quantity = float(parts[0]) * scale
        unit = parts[1]
        ingredient = " ".join(parts[2:])

        values.append(f"{quantity:g} {unit} {ingredient}")

    return values
