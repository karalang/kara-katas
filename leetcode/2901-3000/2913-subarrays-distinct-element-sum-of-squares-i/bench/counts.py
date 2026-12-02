# LeetCode #2913: Subarrays Distinct Element Sum of Squares I -- the
# bench's Python mirror (see counts.kara).


def sum_counts(nums):
    n = len(nums)
    total = 0
    for i in range(n):
        seen = [False] * 101
        distinct = 0
        for j in range(i, n):
            if not seen[nums[j]]:
                seen[nums[j]] = True
                distinct += 1
            total += distinct * distinct
    return total


def main():
    seed = 2913

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    count, rounds, n = 15000, 2, 100
    cases = []
    for _ in range(count):
        top = 1 + next_random() % 100
        cases.append([1 + next_random() % top for _ in range(n)])
    total = 0
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            s = sum_counts(nums)
            total += s
            check = (check * 31 + s + rnd) % 1000000007
    print(f"{count} cases of {n}, {rounds} rounds: sums total {total}, checksum {check}")


main()
