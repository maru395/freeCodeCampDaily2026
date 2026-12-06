months = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12
}

def format_date(date_string):
    month, date, year = date_string.split()
    month = months[month]
    date = date.replace(",", "")

    return f"{year}-{month:02d}-{int(date):02d}"
