# LeetCode #3040: Maximum Number of Operations With the Same Score II --
# the bench twin of score.kara: for each of the three scores the first
# operation can have, a table over every remaining stretch nums[i..j),
# filled from the short stretches up.


def max_operations(nums):
    n = len(nums)
    scores = [nums[0] + nums[1], nums[n - 2] + nums[n - 1], nums[0] + nums[n - 1]]
    best = 0
    for score in scores:
        most = [[0] * (n + 1) for _ in range(n + 1)]
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length
                here = 0
                if nums[i] + nums[i + 1] == score:
                    here = max(here, 1 + most[i + 2][j])
                if nums[j - 2] + nums[j - 1] == score:
                    here = max(here, 1 + most[i][j - 2])
                if nums[i] + nums[j - 1] == score:
                    here = max(here, 1 + most[i + 1][j - 1])
                most[i][j] = here
        best = max(best, most[0][n])
    return best


def main():
    count, size = 10, 2000
    seed = 3040

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = [[1 + nr() % 3 for _ in range(size)] for _ in range(count)]
    check = 0
    for nums in cases:
        check = (check * 31 + max_operations(nums)) % 1000000007
    print(f"{count} arrays of {size} values: checksum {check}")


main()
