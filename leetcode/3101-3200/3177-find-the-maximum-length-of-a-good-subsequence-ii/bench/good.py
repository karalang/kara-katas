# Mirror of good.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def maximum_length(nums, k):
    ending = {}
    overall = [0] * (k + 1)
    for x in nums:
        mine = list(ending.get(x, [0] * (k + 1)))
        for c in range(k, -1, -1):
            mine[c] += 1
            if c > 0:
                mine[c] = max(mine[c], overall[c - 1] + 1)
            overall[c] = max(overall[c], mine[c])
        ending[x] = mine
    return overall[k]


def main():
    seed = [3177]
    arrays = []
    for t in range(100):
        spread = 2 + 10 * t
        nums = []
        for _ in range(5000):
            r = next_random(seed) * 32768
            r += next_random(seed)
            nums.append(r % spread)
        arrays.append(nums)
    total = 0
    check = 0
    for nums in arrays:
        best = maximum_length(nums, 50)
        total += best
        check = (check * 31 + best) % 1000000007
    print(f"100 arrays of 5000 values, k = 50: length sum {total}, checksum {check}")


main()
