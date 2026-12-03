# Mirror of cost.kara (the ★ arm) and its bench.
M = 1000000007


def maximum_total_cost(nums):
    added = nums[0]
    subtracted = -(2 ** 63)
    for x in nums[1:]:
        next_added = max(added, subtracted) + x
        subtracted = added - x
        added = next_added
    return max(added, subtracted)


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def trunc_mod(a, m):
    r = abs(a) % m
    return -r if a < 0 else r


def main():
    seed = [3196]
    arrays = []
    for _ in range(20):
        arrays.append([(next_random(seed) * 32768 + next_random(seed)) % 2000000001 - 1000000000 for _ in range(100000)])
    total = 0
    check = 0
    for _ in range(25):
        for nums in arrays:
            cost = maximum_total_cost(nums)
            total += cost
            check = (check * 31 + trunc_mod(cost, M) + M) % M
    print(f"20 arrays of 100000 values, 25 rounds: cost sum {total}, checksum {check}")


main()
