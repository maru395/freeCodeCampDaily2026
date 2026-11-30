def detect_ai(text):
    dashes = parenthesis = words = 0
    for word in text.split(" "):
        if word == "-":
            dashes += 1
        elif "()" in word:
            parenthesis += 1
        elif len(word) > 6:
            words += 1
    if dashes >= 2 or parenthesis >= 2 or words >= 3:
        return "AI"
    return "Human"
