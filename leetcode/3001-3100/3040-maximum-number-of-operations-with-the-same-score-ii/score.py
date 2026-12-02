# LeetCode #3040: Maximum Number of Operations With the Same Score II --
# the Python mirror of score.kara: for each of the three scores the
# first operation can have, a table over every remaining stretch
# nums[i..j), filled from the short stretches up.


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
    first = max_operations([3, 2, 1, 2, 3, 4])
    second = max_operations([3, 2, 6, 1, 4])
    print(f"{first} {second}")
    same = [5] * 2000
    rising = [7 if i == 600 else i + 1 for i in range(2000)]
    print(f"{max_operations(same)} {max_operations(rising)}")
    seed = 3040

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = check = 0
    for _ in range(2000):
        top = [2, 3, 1000][nr() % 3]
        n = 2 + nr() % [5, 29, 119][nr() % 3]
        nums = [1 + nr() % top for _ in range(n)]
        count = max_operations(nums)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"2000 random arrays: {total} operations, checksum {check}")


main()
