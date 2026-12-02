# LeetCode #3034: Number of Subarrays That Match a Pattern I -- the
# Python mirror of pattern.kara: every start tried, and each step of the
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
    first = count_matching_subarrays([1, 2, 3, 4, 5, 6], [1, 1])
    second = count_matching_subarrays([1, 4, 4, 1, 3, 5, 5, 3], [1, 0, -1])
    print(f"{first} {second}")
    flat = [7] * 100
    zig = [1 + i % 2 for i in range(100)]
    a = count_matching_subarrays(flat, [0] * 99)
    b = count_matching_subarrays(flat, [0])
    c = count_matching_subarrays(zig, [1, -1])
    print(f"{a} {b} {c}")
    seed = 3034

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = check = 0
    for _ in range(20000):
        top = [2, 3, 1000000000][nr() % 3]
        n = 2 + nr() % 99
        longest = min([2, 4, 8][nr() % 3], n - 1)
        m = 1 + nr() % longest
        nums = [1 + nr() % top for _ in range(n)]
        pattern = [nr() % 3 - 1 for _ in range(m)]
        count = count_matching_subarrays(nums, pattern)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random cases: {total} matches, checksum {check}")


main()
