# LeetCode #1884: Egg Drop With 2 Eggs and N Floors -- the bench in Python:
# the same ★ algorithm and workload as two_egg_drop.kara.


def two_egg_drop(n):
    k = 0
    while k * (k + 1) // 2 < n:
        k += 1
    return k


def main():
    check = 0
    for call in range(10000000):
        n = 1 + (check * 7 + call) % 1000
        check = (check * 31 + two_egg_drop(n)) % 1000000007
    print(f"10000000 calls: checksum {check}")


main()
