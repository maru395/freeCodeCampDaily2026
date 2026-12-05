import math


def count_permutations(s):
  n = len(s)
  dic = {}
  for c in s:
    dic[c] = dic.get(c, 0) + 1

  denominator = math.prod(math.factorial(count) for count in dic.values())
  return math.factorial(n) // denominator
