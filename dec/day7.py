def compress_string(sentence):
    freq = {}
    for word in sentence.split(" "):
        if word not in freq:
            freq[word] = 1
        else:
            freq[word] += 1
    return " ".join(f"{key}({value})" if value > 1 else key for key, value in freq.items())
