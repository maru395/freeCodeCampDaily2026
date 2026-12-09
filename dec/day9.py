def most_frequent(arr):
    freq = {}
    for element in arr:
        if element not in freq:
            freq[element] = 1
        else:
            freq[element] += 1
    # return max(freq, key=freq.get)
    n = max(freq.values())
    for key, value in freq.items():
        if value == n:
            return key
    return 0
