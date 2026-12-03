# LeetCode #3233 -- a number has exactly two proper divisors only when
# it is the square of a prime, 1 and the prime. So the answer is the
# size of the range less the primes p with l <= p * p <= r, found with
# a sieve of Eratosthenes up to the square root of r.
# O(sqrt(r) log log r)
from math import isqrt


def non_special_count(l, r):
    top = isqrt(r)
    prime = [True] * (top + 1)
    special = 0
    for p in range(2, top + 1):
        if prime[p]:
            if p * p >= l:
                special += 1
            for m in range(p * p, top + 1, p):
                prime[m] = False
    return r - l + 1 - special



def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3233]
    ranges = []
    for _ in range(40):
        x = next_random(seed)
        a = 1 + (x * 32768 + next_random(seed)) % 1000000000
        x = next_random(seed)
        b = 1 + (x * 32768 + next_random(seed)) % 1000000000
        ranges.append((min(a, b), max(a, b)))
    total = 0
    check = 0
    for _ in range(70):
        for l, r in ranges:
            count = non_special_count(l, r)
            total += count
            check = (check * 31 + count % 1000003) % 1000000007
    print(f"40 ranges, 70 rounds: count sum {total}, checksum {check}")


main()
