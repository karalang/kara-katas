# LeetCode #1925: Count Square Sum Triples -- bench: the ★ arm, 3000 calls,
# each `n` from 200 to 250 drawn from the checksum so far
from math import isqrt


def count_triples(n):
    count = 0
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            s = a * a + b * b
            c = isqrt(s)
            if c <= n and c * c == s:
                count += 1
    return count


def main():
    check = 0
    for i in range(3000):
        n = 200 + (check + i) % 51
        check = (check * 31 + count_triples(n)) % 1000000007
    print(f"3000 calls: checksum {check}")


main()
