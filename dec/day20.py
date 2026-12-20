def purge_most_frequent(arr):
    freq = {}
    for element in arr:
        if element not in freq:
            freq[element] = 1
        else:
            freq[element] += 1

    if not freq:
        return []

    max_count = max(freq.values())
    return [element for element in arr if freq[element] != max_count]
