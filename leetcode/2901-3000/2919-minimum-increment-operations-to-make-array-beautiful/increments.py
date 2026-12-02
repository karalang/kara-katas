# LeetCode #2919: Minimum Increment Operations to Make Array Beautiful
# -- the Python mirror of the ★ arm (increments.kara): three rolling
# costs, each the raise of the last number raised plus the cheapest of
# the three before.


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

    def draw(top):
        hi = next_random()
        return (hi * 32768 + next_random()) % (top + 1)

    print(f"{min_increment_operations([2, 3, 0, 0, 2], 4)} {min_increment_operations([0, 1, 3, 3], 5)} {min_increment_operations([1, 1, 2], 1)}")
    print(min_increment_operations([0] * 100000, 1000000000))
    bounds = [10, 1000, 1000000000]
    free = 0
    check = 0
    for c in range(3003):
        n = 3 + next_random() % 298 if c < 3000 else 100000
        top = bounds[next_random() % 3]
        nums = [draw(top) for _ in range(n)]
        k = draw(top)
        answer = min_increment_operations(nums, k)
        if answer == 0:
            free += 1
        check = (check * 31 + answer) % 1000000007
    print(f"3003 random cases: {free} already beautiful, checksum {check}")


main()
