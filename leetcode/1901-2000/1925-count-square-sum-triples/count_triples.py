# LeetCode #1925: Count Square Sum Triples --
# the ★ arm in Python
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
    print(f"{count_triples(5)} {count_triples(10)}")
    print(f"{count_triples(1)} {count_triples(4)} {count_triples(13)} {count_triples(25)} {count_triples(65)}")
    print(f"the most: {count_triples(250)} {count_triples(249)}")
    none = 0
    check = 0
    for n in range(1, 251):
        got = count_triples(n)
        if got == 0:
            none += 1
        check = (check * 31 + got) % 1000000007
    print(f"every n to 250: {none} with no triple, checksum {check}")


main()
