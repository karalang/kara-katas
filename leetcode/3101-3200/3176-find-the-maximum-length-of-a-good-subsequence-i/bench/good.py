# Mirror of good.kara's bench (the ★ arm).


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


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


def main():
    seed = [3176]
    arrays = []
    for t in range(12):
        spread = 2 + 5 * t
        arrays.append([next_random(seed) % spread for _ in range(500)])
    total = 0
    check = 0
    for nums in arrays:
        best = maximum_length(nums, 25)
        total += best
        check = (check * 31 + best) % 1000000007
    print(f"12 arrays of 500 values, k = 25: length sum {total}, checksum {check}")


main()
