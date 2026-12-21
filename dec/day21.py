def daylight_hours(latitude):
    if latitude <= -82.5:
        return 24
    elif latitude <= -67.5:
        return 23
    elif latitude <= -52.5:
        return 21
    elif latitude <= -37.5:
        return 15
    elif latitude <= -22.5:
        return 13
    elif latitude <= -7.5:
        return 12
    elif latitude <= 7.5:
        return 12
    elif latitude <= 22.5:
        return 11
    elif latitude <= 37.5:
        return 10
    elif latitude <= 52.5:
        return 9
    elif latitude <= 67.5:
        return 6
    elif latitude <= 82.5:
        return 2
    else:
        return 0
