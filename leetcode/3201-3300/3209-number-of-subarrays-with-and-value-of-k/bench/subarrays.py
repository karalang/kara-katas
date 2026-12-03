# Mirror of subarrays.kara (the ★ arm) and its bench.


def count_subarrays(nums, k):
    ending = []
    count = 0
    for x in nums:
        nxt = []
        for value, starts in ending:
            v = value & x
            if len(nxt) > 0 and nxt[-1][0] == v:
                nxt[-1][1] += starts
            else:
                nxt.append([v, starts])
        if len(nxt) > 0 and nxt[-1][0] == x:
            nxt[-1][1] += 1
        else:
            nxt.append([x, 1])
        for value, starts in nxt:
            if value == k:
                count += starts
        ending = nxt
    return count


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3209]
    arrays = []
    ks = []
    for _ in range(4):
        nums = [536870911 ^ (1 << (next_random(seed) % 29)) for _ in range(100000)]
        start = next_random(seed) % 99990
        k = 536870911
        for v in nums[start:start + 4]:
            k &= v
        arrays.append(nums)
        ks.append(k)
    total = 0
    check = 0
    for _ in range(3):
        for t, nums in enumerate(arrays):
            count = count_subarrays(nums, ks[t])
            total += count
            check = (check * 31 + count) % 1000000007
    print(f"4 arrays of 100000 values, 3 rounds: count sum {total}, checksum {check}")


main()
