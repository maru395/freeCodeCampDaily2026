from datetime import datetime

def calculate_age(birthday):
    past = datetime.strptime(birthday, "%Y-%m-%d")
    now =  datetime.strptime("2025-11-27", "%Y-%m-%d")
    return int((now - past).days / 365.2425)
