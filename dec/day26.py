import math

def sum_divisors(n):

    return sum([d for i in range(1, math.isqrt(n) + 1) if n % i == 0 for d in ({i, n // i})])
