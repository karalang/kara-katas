# LeetCode #3082 bench -- the ★ arm: each value out of both, in the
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
    count, size, k, rounds = 500, 100, 100, 10
    seed = 3082

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = [[1 + nr() % 60 for _ in range(size)] for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + sum_of_power(nums, k) + rnd) % MOD
    print(f"{count} arrays of {size} values up to 60 with k = {k}, {rounds} rounds: checksum {check}")


main()
