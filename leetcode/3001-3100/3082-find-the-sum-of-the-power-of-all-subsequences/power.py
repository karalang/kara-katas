# LeetCode #3082 -- the ★ arm's mirror: each value out of both, in the
# outer subsequence only, or in both; ways[s] over the inner sums
# doubles and takes in the ways that reach s with the value.

MOD = 1000000007


def sum_of_power(nums, k):
    ways = [0] * (k + 1)
    ways[0] = 1
    for x in nums:
        for s in range(k, -1, -1):
            with_x = ways[s - x] if s >= x else 0
            ways[s] = (2 * ways[s] + with_x) % MOD
    return ways[k]


def main():
    seed = 3082

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{sum_of_power([1, 2, 3], 3)} {sum_of_power([2, 3, 3], 5)} {sum_of_power([1, 2, 3], 7)}")
    ones = [1] * 100
    wide = [1 + nr() % 60 for _ in range(100)]
    print(f"{sum_of_power(ones, 50)} {sum_of_power(wide, 100)}")
    total = 0
    check = 0
    for _ in range(3000):
        top = [3, 10, 100][nr() % 3]
        n = 1 + nr() % 20
        nums = [1 + nr() % top for _ in range(n)]
        k = 1 + nr() % 100
        p = sum_of_power(nums, k)
        total += p
        check = (check * 31 + p) % MOD
    print(f"3000 random cases: power sum {total}, checksum {check}")


main()
