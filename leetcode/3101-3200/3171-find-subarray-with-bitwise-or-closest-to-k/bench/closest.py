# Mirror of closest.kara's bench (the ★ arm).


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
    seed = [3171]
    cases = []
    for c in range(16):
        if c % 2 == 0:
            nums = [value(1000000000, seed) for _ in range(100000)]
        else:
            nums = [1 << (next_random(seed) % 30) for _ in range(100000)]
        cases.append((nums, value(1000000000, seed)))
    total = 0
    check = 0
    for nums, k in cases:
        gap = minimum_difference(nums, k)
        total += gap
        check = (check * 31 + gap) % 1000000007
    print(f"16 arrays of 100000 values: gaps sum {total}, checksum {check}")


main()
