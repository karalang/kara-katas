# LeetCode #2927: Distribute Candies Among Children III -- the Python
# mirror of the ★ arm (candies.kara): inclusion and exclusion over the
# children given more than the limit.


def distribute_candies(n, limit):
    ways = 0
    picks = [1, 3, 3, 1]
    for k in range(4):
        rest = n - k * (limit + 1)
        if rest < 0:
            break
        free = (rest + 2) * (rest + 1) // 2
        if k % 2 == 0:
            ways += picks[k] * free
        else:
            ways -= picks[k] * free
    return ways


def main():
    seed = 2927

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{distribute_candies(5, 2)} {distribute_candies(3, 3)}")
    print(f"{distribute_candies(100000000, 100000000)} {distribute_candies(100000000, 1)} {distribute_candies(100000000, 33333334)}")
    zero = 0
    check = 0
    for _ in range(20000):
        top = [10, 1000, 100000000][next_random() % 3]
        hi = next_random()
        n = 1 + (hi * 32768 + next_random()) % top
        hi = next_random()
        limit = 1 + (hi * 32768 + next_random()) % top
        ways = distribute_candies(n, limit)
        if ways == 0:
            zero += 1
        check = (check * 31 + ways % 1000000007) % 1000000007
    print(f"20000 random cases: {zero} with no way, checksum {check}")


main()
