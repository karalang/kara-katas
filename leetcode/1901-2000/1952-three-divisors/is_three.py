# LeetCode #1952: Three Divisors -- the ★ arm in Python


def is_three(n):
    # exactly three divisors, 1, p and p^2, is the square of a prime
    r = 1
    while (r + 1) * (r + 1) <= n:
        r += 1
    if r * r != n or r < 2:
        return False
    d = 2
    while d * d <= r:
        if r % d == 0:
            return False
        d += 1
    return True


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def b(x):
    return "true" if x else "false"


def main():
    global seed
    print(b(is_three(2)), b(is_three(4)))
    print(" ".join(b(is_three(n)) for n in [1, 8, 9, 49, 36, 9409, 10000]))
    count = 0
    most = 0
    for n in range(1, 10001):
        if is_three(n):
            count += 1
            most = (most * 31 + n) % 1000000007
    print(f"the most: {count} of 1 to 10^4, checksum {most}")
    seed = 1952
    check = 0
    for _ in range(3000):
        r = 1 + next_random() % 100
        n = r * r if next_random() % 2 == 0 else 1 + next_random() % 10000
        check = (check * 31 + (n if is_three(n) else 1)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
