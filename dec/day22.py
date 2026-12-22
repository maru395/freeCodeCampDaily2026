multiplier = {
    "USD" : 1,
    "EUR" : 1.1,
    "GBP" : 1.25,
    "JPY" : 0.007,
    "CAD" : 0.75
}

def buy_items(funds, items):
    total = float(funds[0]) * multiplier[funds[1]]
    count = 0
    for item in items:
        item_total = float(item[0]) * multiplier[item[1]]
        total -= item_total
        if total >= 0:
            count += 1 
        else:
            break
    if count == len(items):
        return "Buy them all!"
    else:
        return f"Buy the first {count} items."
