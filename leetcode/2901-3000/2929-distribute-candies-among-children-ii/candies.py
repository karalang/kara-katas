# LeetCode #2929: Distribute Candies Among Children II -- the Python
# mirror of the ★ arm (candies.kara): the first child's share swept, the
# second's range counted for each.


def distribute_candies(n, limit):
    ways = 0
    for a in range(min(n, limit) + 1):
        s = n - a
        low = max(s - limit, 0)
        high = min(s, limit)
        if low <= high:
            ways += high - low + 1
    return ways


def main():
    seed = 2929

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{distribute_candies(5, 2)} {distribute_candies(3, 3)}")
    print(f"{distribute_candies(1000000, 1000000)} {distribute_candies(1000000, 1)} {distribute_candies(1000000, 333334)}")
    zero = 0
    check = 0
    for c in range(2003):
        top = [10, 1000][next_random() % 2] if c < 2000 else 1000000
        hi = next_random()
        n = 1 + (hi * 32768 + next_random()) % top
        hi = next_random()
        limit = 1 + (hi * 32768 + next_random()) % top
        ways = distribute_candies(n, limit)
        if ways == 0:
            zero += 1
        check = (check * 31 + ways % 1000000007) % 1000000007
    print(f"2003 random cases: {zero} with no way, checksum {check}")


main()
