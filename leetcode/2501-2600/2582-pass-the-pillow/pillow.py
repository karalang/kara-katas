# LeetCode #2582: Pass the Pillow -- Python mirror of the ★ arm
# (pillow.kara): whole crossings of n - 1 seconds counted, and the
# seconds left walked forward from person 1 or back from person n.


def pass_the_pillow(n, time):
    crossings = time // (n - 1)
    rest = time % (n - 1)
    if crossings % 2 == 0:
        return 1 + rest
    return n - rest


seed = 2582


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    for n, time in [(4, 5), (3, 2), (2, 1), (2, 1000), (1000, 999), (1000, 1000)]:
        print(f"n = {n}, time = {time} -> {pass_the_pillow(n, time)}")
    for count, most_n, most_time in [(2000, 20, 100), (2000, 1000, 1000)]:
        total = check = 0
        for _ in range(count):
            n = next_random() % (most_n - 1) + 2
            time = next_random() % most_time + 1
            at = pass_the_pillow(n, time)
            total += at
            check = (check * 31 + at) % 1000000007
        print(f"{count} pairs of n to {most_n} and time to {most_time}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
