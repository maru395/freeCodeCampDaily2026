def is_valid_message(message, validation):
    words = message.lower().split(" ")
    print(words)
    if len(words) != len(validation):
        return False
    for i, word in enumerate(words):
        if word[0] != validation[i].lower() :
            return False
    return True
