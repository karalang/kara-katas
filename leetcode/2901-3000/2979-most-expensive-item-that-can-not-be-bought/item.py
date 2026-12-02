# LeetCode #2979: Most Expensive Item That Can Not Be Bought -- the
# mirror of item.kara: Sylvester's p * q - p - q.


def most_expensive_item(prime_one, prime_two):
    return prime_one * prime_two - prime_one - prime_two


SEED = [0]


def next_random():
    SEED[0] = (SEED[0] * 1103515245 + 12345) % 2147483648
    return SEED[0] // 65536


def primes_below(n):
    composite = [False] * n
    primes = []
    for p in range(2, n):
        if not composite[p]:
            primes.append(p)
            for m in range(p * p, n, p):
                composite[m] = True
    return primes


def main():
    print(f"{most_expensive_item(2, 5)} {most_expensive_item(5, 7)}")
    print(f"{most_expensive_item(11, 9089)} {most_expensive_item(9089, 11)}")
    primes = primes_below(10000)
    SEED[0] = 2979
    total = 0
    check = 0
    drawn = 0
    while drawn < 2000:
        a = primes[next_random() % len(primes)]
        b = primes[next_random() % len(primes)]
        if a == b or a * b >= 100000:
            continue
        drawn += 1
        price = most_expensive_item(a, b)
        total += price
        check = (check * 31 + price) % 1000000007
    print(f"2000 random pairs: prices {total}, checksum {check}")


main()
