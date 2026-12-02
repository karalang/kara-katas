# LeetCode #3036: Number of Subarrays That Match a Pattern II -- the
# Python mirror of matching.kara: Knuth-Morris-Pratt over the signs of
# the steps, the pattern's failure table built once, the matched length
# falling back through it on a mismatch.


def sign(x):
    return (x > 0) - (x < 0)


def count_matching_subarrays(nums, pattern):
    m = len(pattern)
    fail = [0] * m
    k = 0
    for i in range(1, m):
        while k > 0 and pattern[i] != pattern[k]:
            k = fail[k - 1]
        if pattern[i] == pattern[k]:
            k += 1
        fail[i] = k
    count = 0
    k = 0
    for i in range(1, len(nums)):
        s = sign(nums[i] - nums[i - 1])
        while k > 0 and (k == m or s != pattern[k]):
            k = fail[k - 1]
        if s == pattern[k]:
            k += 1
        if k == m:
            count += 1
    return count


def main():
    first = count_matching_subarrays([1, 2, 3, 4, 5, 6], [1, 1])
    second = count_matching_subarrays([1, 4, 4, 1, 3, 5, 5, 3], [1, 0, -1])
    print(f"{first} {second}")
    flat = [7] * 1000000
    zig = [1 + i % 2 for i in range(1000000)]
    hills = [10 + i % 6 if i % 6 <= 3 else 16 - i % 6 for i in range(1000000)]
    a = count_matching_subarrays(flat, [0])
    b = count_matching_subarrays(zig, [1, -1])
    c = count_matching_subarrays(hills, [1, 1, -1, -1])
    print(f"{a} {b} {c}")
    seed = 3036

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = check = 0
    for _ in range(3000):
        top = [2, 3, 1000000000][nr() % 3]
        n = 2 + nr() % 999
        longest = min([2, 4, 8][nr() % 3], n - 1)
        m = 1 + nr() % longest
        nums = [1 + nr() % top for _ in range(n)]
        pattern = [nr() % 3 - 1 for _ in range(m)]
        count = count_matching_subarrays(nums, pattern)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"3000 random cases: {total} matches, checksum {check}")


main()
