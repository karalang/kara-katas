# LeetCode #2979: Most Expensive Item That Can Not Be Bought -- the bench
# mirror of item.kara: Sylvester's p * q - p - q, each call's pair chosen
# by the checksum so far.


def most_expensive_item(prime_one, prime_two):
    return prime_one * prime_two - prime_one - prime_two


def main():
    calls = 10000000
    composite = [False] * 10000
    primes = []
    for p in range(2, 10000):
        if not composite[p]:
            primes.append(p)
            for m in range(p * p, 10000, p):
                composite[m] = True
    pairs = [(a, b) for a in primes for b in primes if a != b and a * b < 100000]
    check = 0
    n = len(pairs)
    for _ in range(calls):
        a, b = pairs[check % n]
        check = (check * 31 + most_expensive_item(a, b)) % 1000000007
    print(f"{calls} calls over {n} pairs: checksum {check}")


main()
