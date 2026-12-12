
def update_inventory(inventory, shipment):
    inv = {}
    for value in inventory:
        if value[1] not in inv:
            inv[value[1]] = value[0]
        else:
            inv[value[1]] += value[0]
    for value in shipment:
        if value[1] not in inv:
            inv[value[1]] = value[0]
        else:
            inv[value[1]] += value[0]

    return list([value, key] for key, value in inv.items())
