# LeetCode #2919: Minimum Increment Operations to Make Array Beautiful
# -- the bench's Python mirror (see increments.kara).


def min_increment_operations(nums, k):
    a = b = c = 0
    for x in nums:
        a, b, c = b, c, max(k - x, 0) + min(a, b, c)
    return min(a, b, c)


def main():
    seed = 2919

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def draw():
        hi = next_random()
        return (hi * 32768 + next_random()) % 1000000001

    count, rounds, n = 60, 10, 100000
    cases = []
    for _ in range(count):
        nums = [draw() for _ in range(n)]
        k = draw()
        cases.append((nums, k))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = (check * 31 + min_increment_operations(nums, k) + rnd) % 1000000007
    print(f"{count} arrays of {n}, {rounds} rounds: checksum {check}")


main()
