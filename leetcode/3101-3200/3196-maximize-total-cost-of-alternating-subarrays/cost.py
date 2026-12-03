# LeetCode #3196 -- the states arm in Python, mirrored line for line.
M = 1000000007


def maximum_total_cost(nums):
    added = nums[0]
    subtracted = -(2 ** 63)
    for x in nums[1:]:
        next_added = max(added, subtracted) + x
        subtracted = added - x
        added = next_added
    return max(added, subtracted)


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw_value(spread, seed):
    wide = next_random(seed) * 32768 + next_random(seed)
    return wide % (2 * spread + 1) - spread


def trunc_mod(a, m):
    r = abs(a) % m
    return -r if a < 0 else r


def main():
    examples = [[1, -2, 3, 4], [1, -1, 1, -1], [0], [1, -1], [-5], [-1, -1, -1]]
    print("[" + ", ".join(str(maximum_total_cost(e)) for e in examples) + "]")
    seed = [3196]
    high = [1000000000] * 100000
    low = [-1000000000] * 100000
    drawn = [draw_value(1000000000, seed) for _ in range(100000)]
    print(f"[{maximum_total_cost(high)}, {maximum_total_cost(low)}, {maximum_total_cost(drawn)}]")
    total = 0
    check = 0
    for t in range(3000):
        n = 1 + next_random(seed) % 40
        spread = 1000000000 if t % 2 == 0 else 9
        nums = [draw_value(spread, seed) for _ in range(n)]
        cost = maximum_total_cost(nums)
        total += cost
        check = (check * 31 + trunc_mod(cost, M) + M) % M
    print(f"3000 random arrays: cost sum {total}, checksum {check}")


main()
