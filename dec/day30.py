import re

def string_sum(s):
    num = re.findall(r"\d+", s)
    return sum(int(x) for x in num)
