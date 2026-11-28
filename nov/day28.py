def compare(word, guess):
    counts = {}
    result = ["0"] * len(word)

    # Pass 1: exact matches. Count the secret letters that are NOT exactly matched.
    for w, g in zip(word, guess):
        if w != g:
            counts[w] = counts.get(w, 0) + 1

    for i, (w, g) in enumerate(zip(word, guess)):
        if w == g:
            result[i] = "2"

    # Pass 2: partial matches, left to right, using the leftover letters
    for i, g in enumerate(guess):
        if result[i] == "2":
            continue
        if counts.get(g, 0) > 0:
            result[i] = "1"
            counts[g] -= 1

    return "".join(result)
