# LeetCode #2918: Minimum Equal Sum of Two Arrays After Replacing Zeros
# -- the bench's Python mirror (see sum.kara).


def min_sum(nums1, nums2):
    low1 = zeros1 = 0
    for x in nums1:
        low1 += x
        if x == 0:
            low1 += 1
            zeros1 += 1
    low2 = zeros2 = 0
    for x in nums2:
        low2 += x
        if x == 0:
            low2 += 1
            zeros2 += 1
    if low1 < low2 and zeros1 == 0 or low2 < low1 and zeros2 == 0:
        return -1
    return max(low1, low2)


def main():
    seed = 2918

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def random_array(n, zero_odds):
        out = []
        for _ in range(n):
            if zero_odds > 0 and next_random() % zero_odds == 0:
                out.append(0)
            else:
                hi = next_random()
                out.append(1 + (hi * 32768 + next_random()) % 1000000)
        return out

    count, rounds, n = 100, 10, 100000
    odds = [2, 50, 0]
    cases = []
    for c in range(count):
        nums1 = random_array(n, odds[c % 3])
        nums2 = random_array(n, odds[c // 3 % 3])
        cases.append((nums1, nums2))
    none = 0
    check = 0
    for _ in range(rounds):
        for nums1, nums2 in cases:
            answer = min_sum(nums1, nums2)
            if answer < 0:
                none += 1
            check = (check * 31 + answer + 1) % 1000000007
    print(f"{count} pairs of {n}, {rounds} rounds: {none} with no equal sum, checksum {check}")


main()
