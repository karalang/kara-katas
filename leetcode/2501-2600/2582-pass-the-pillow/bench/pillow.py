# LeetCode #2582: Pass the Pillow -- the ★ arm in Python, benched: the
# same closed form and the same workload as pillow.kara.


def pass_the_pillow(n, time):
    crossings = time // (n - 1)
    rest = time % (n - 1)
    if crossings % 2 == 0:
        return 1 + rest
    return n - rest


def main():
    seed = 2582
    check = 0
    for _ in range(20000000):
        seed = (seed * 1103515245 + 12345) % 2147483648
        n = seed // 65536 % 999 + 2
        seed = (seed * 1103515245 + 12345) % 2147483648
        time = seed // 65536 % 1000 + 1
        check = (check * 31 + pass_the_pillow(n, time)) % 1000000007
    print(f"20000000 pairs of n and time to 1000: checksum {check}")


main()
