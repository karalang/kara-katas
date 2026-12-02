# Mirror of good.kara (the ★ arm) and its harness.


def maximum_length(nums, k):
    n = len(nums)
    longest = [[1] * (k + 1) for _ in range(n)]
    best = 0
    for i in range(n):
        for c in range(k + 1):
            for p in range(i):
                if nums[p] == nums[i]:
                    longest[i][c] = max(longest[i][c], longest[p][c] + 1)
                elif c > 0:
                    longest[i][c] = max(longest[i][c], longest[p][c - 1] + 1)
        best = max(best, longest[i][k])
    return best


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    examples = [
        ([1, 2, 1, 1, 3], 2),
        ([1, 2, 3, 4, 5, 1], 0),
        ([7], 0),
        ([1, 2, 1, 2, 1, 2], 0),
        ([5, 5, 9, 5, 5], 1),
    ]
    answers = [maximum_length(nums, k) for nums, k in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3176]
    big = []
    for spread in [3, 40, 1000000000]:
        nums = []
        for _ in range(500):
            r = next_random(seed) * 32768
            r += next_random(seed)
            nums.append(r % spread)
        big.append(maximum_length(nums, 25))
    print("[" + ", ".join(str(b) for b in big) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        nums = [1 + next_random(seed) % 4 for _ in range(n)]
        k = next_random(seed) % (n + 1)
        best = maximum_length(nums, k)
        total += best
        check = (check * 31 + best) % 1000000007
    print(f"3000 random arrays: length sum {total}, checksum {check}")


main()
