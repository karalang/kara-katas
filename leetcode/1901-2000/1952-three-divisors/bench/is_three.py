# LeetCode #1952 bench: 3000000 calls of the ★ arm, each on the `n` from 1
# to 10^4 the checksum so far picks, half of them squares.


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


def main():
    check = 0
    for _ in range(3000000):
        r = 1 + check % 100
        n = r * r if check % 2 == 0 else 1 + check % 10000
        check = (check * 31 + (7 if is_three(n) else 3)) % 1000000007
    print(f"3000000 calls: checksum {check}")


main()
