def speed_check(speed_mph, speed_limit_kph):
    kph = round(speed_mph * 1.60934, 1)
    if kph < speed_limit_kph:
        return "Not Speeding"
    elif  kph < speed_limit_kph + 5:
        return "Warning"
    return "Ticket"
