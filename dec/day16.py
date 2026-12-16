def has_consonant_count(text, target):
    vowels = "aeiou"
    count = 0
    for c in text:
        if c.lower() not in vowels and c.isalpha():
            count += 1
    return count == target
