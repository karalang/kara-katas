# LeetCode #2908: Minimum Sum of Mountain Triplets I -- the bench's Python
# mirror (see mountain.kara).


def minimum_sum(nums):
    n = len(nums)
    best = -1
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] < nums[j] and nums[k] < nums[j]:
                    s = nums[i] + nums[j] + nums[k]
                    if best < 0 or s < best:
                        best = s
    return best


def main():
    seed = 2908

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 5000, 2, 50
    cases = []
    for _ in range(count):
        top = 1 + next_random() % 50
        cases.append([1 + next_random() % top for _ in range(n)])
    total = 0
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            best = minimum_sum(nums)
            total += best
            check = (check * 31 + best + 1 + rnd) % 1000000007
    print(f"{count} cases of {n}, {rounds} rounds: sums total {total}, checksum {check}")


main()
