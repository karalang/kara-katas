# LeetCode #3034: Number of Subarrays That Match a Pattern I -- the
# bench twin of pattern.kara: every start tried, and each step of the
# pattern checked against the step between the two heights it covers,
# stopping at the first mismatch.


def count_matching_subarrays(nums, pattern):
    n, m = len(nums), len(pattern)
    count = 0
    for i in range(n - m):
        matches = True
        for k in range(m):
            a, b = nums[i + k], nums[i + k + 1]
            if pattern[k] == 1:
                fits = b > a
            elif pattern[k] == 0:
                fits = b == a
            else:
                fits = b < a
            if not fits:
                matches = False
                break
        if matches:
            count += 1
    return count


def main():
    count, size, rounds = 100000, 100, 5
    seed = 3034

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        nums = [1 + nr() % 3 for _ in range(size)]
        m = 1 + nr() % 6
        pattern = [nr() % 3 - 1 for _ in range(m)]
        cases.append((nums, pattern))
    check = 0
    for rnd in range(rounds):
        for nums, pattern in cases:
            check = (check * 31 + count_matching_subarrays(nums, pattern) + rnd) % 1000000007
    print(f"{count} cases of {size} heights, {rounds} rounds: checksum {check}")


main()
