# LeetCode #1884: Egg Drop With 2 Eggs and N Floors -- the ★ arm in Python


def two_egg_drop(n):
    k = 0
    while k * (k + 1) // 2 < n:
        k += 1
    return k


def main():
    print(f"{two_egg_drop(2)} {two_egg_drop(100)}")
    print(" ".join(str(two_egg_drop(n)) for n in [1, 3, 4, 6, 7, 10, 11]))
    print(f"the most: {two_egg_drop(1000)} {two_egg_drop(990)} {two_egg_drop(991)} {two_egg_drop(989)}")
    total = 0
    check = 0
    for n in range(1, 301):
        k = two_egg_drop(n)
        total += k
        check = (check * 31 + k) % 1000000007
    print(f"every height from 1 to 300: {total} drops in all, checksum {check}")


main()
