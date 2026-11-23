def count_characters(sentence):
    seen = dict()
    for letter in sentence:
        letter = letter.lower()
        if letter.isalpha():
            if letter not in seen:
                seen[letter] = 1
            else:
                seen[letter] += 1
    return [f"{key} {value}" for key, value in sorted(seen.items())]
