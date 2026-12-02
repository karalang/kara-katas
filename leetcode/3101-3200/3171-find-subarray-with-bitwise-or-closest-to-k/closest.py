# Mirror of closest.kara (the ★ arm): the distinct ORs of the subarrays
# ending at each index, rebuilt per index and each compared with k.


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def value(top, seed):
    return 1 + (next_random(seed) * 32768 + next_random(seed)) % top


def minimum_difference(nums, k):
    ending = []
    best = 1 << 62
    for x in nums:
        nxt = [x]
        for v in ending:
            joined = v | x
            if joined != nxt[-1]:
                nxt.append(joined)
        for v in nxt:
            best = min(best, abs(k - v))
        ending = nxt
    return best


def main():
    tops = [1000000000] * 10
    answers = [
        minimum_difference([1, 2, 4, 5], 3),
        minimum_difference([1, 3, 1, 3], 2),
        minimum_difference([1], 10),
        minimum_difference([1, 2, 4, 8], 15),
        minimum_difference(tops, 1),
    ]
    print("[" + ", ".join(map(str, answers)) + "]")
    seed = [3171]
    line = []
    wide = [value(1000000000, seed) for _ in range(100000)]
    line.append(minimum_difference(wide, value(1000000000, seed)))
    single = [1 << (next_random(seed) % 30) for _ in range(100000)]
    line.append(minimum_difference(single, 123456789))
    small = [value(1000, seed) for _ in range(100000)]
    line.append(minimum_difference(small, 777))
    print("[" + ", ".join(map(str, line)) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        nums = [1 + next_random(seed) % 64 for _ in range(n)]
        k = 1 + next_random(seed) % 100
        gap = minimum_difference(nums, k)
        total += gap
        check = (check * 31 + gap) % 1000000007
    print(f"3000 random arrays: gaps sum {total}, checksum {check}")


main()
