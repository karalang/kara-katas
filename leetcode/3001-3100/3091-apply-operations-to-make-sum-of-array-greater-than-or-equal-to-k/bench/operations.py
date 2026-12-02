# LeetCode #3091 bench -- the ★ arm's mirror: every value x the copies
# may end at, x - 1 increases then ceil(k / x) - 1 duplicates.


def min_operations(k):
    return min((x - 1) + (k + x - 1) // x - 1 for x in range(1, k + 1))


def main():
    top = 10000
    check = 0
    for k in range(1, top + 1):
        check = (check * 31 + min_operations(k)) % 1000000007
    print(f"every k from 1 to {top}: checksum {check}")


main()
