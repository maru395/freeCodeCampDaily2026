def pairwise(arr, target):
    seen = {}
    pairs = []
    for i, val in enumerate(arr):
        if target - val in seen:
            pairs.append(seen[target - val])
            pairs.append(i)
        if val not in seen:
            seen[val] = i
    return sum(pairs)

# note to self claude said theres a bug if elements got reused
