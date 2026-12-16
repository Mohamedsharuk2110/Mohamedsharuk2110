import math

def is_prime(n: int) -> bool:
    # Numbers less than or equal to 1 are not prime
    if n <= 1:
        return False
    # 2 and 3 are prime numbers
    if n <= 3:
        return True
    # Eliminate multiples of 2 and 3 early
    if n % 2 == 0 or n % 3 == 0:
        return False

    # Check factors up to sqrt(n) using the 6k ± 1 optimization
    limit = math.isqrt(n)
    for i in range(5, limit + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False

    return True

# Sample Input
print(is_prime(17))  # Output: True
