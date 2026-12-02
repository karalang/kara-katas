# LeetCode #2915: Length of the Longest Subsequence That Sums to Target --
# the Python mirror of the ★ arm (longest.kara): a 0/1 knapsack on the
# count, the sums walked downward.


def length_of_longest_subsequence(nums, target):
    best = [-1] * (target + 1)
    best[0] = 0
    for x in nums:
        for s in range(target, x - 1, -1):
            if best[s - x] >= 0:
                best[s] = max(best[s], best[s - x] + 1)
    return best[target]


seed = 2915


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    f = length_of_longest_subsequence
    print(f([1, 2, 3, 4, 5], 9), f([4, 1, 3, 2, 1, 5], 7), f([1, 1, 5, 4, 5], 3))
    print(f([1] * 1000, 1000))
    none = total = check = 0
    for c in range(303):
        n = 1 + next_random() % 200 if c < 300 else 1000
        top = 1 + next_random() % 1000
        nums = [1 + next_random() % top for _ in range(n)]
        target = 1 + next_random() % 1000
        longest = f(nums, target)
        if longest < 0:
            none += 1
        else:
            total += longest
        check = (check * 31 + longest + 1) % 1000000007
    print(f"303 random cases: {none} with no subsequence, lengths total {total}, checksum {check}")


main()
