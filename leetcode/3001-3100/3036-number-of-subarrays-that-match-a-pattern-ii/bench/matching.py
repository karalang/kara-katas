# LeetCode #3036: Number of Subarrays That Match a Pattern II -- the
# bench twin of matching.kara: Knuth-Morris-Pratt over the signs of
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


def next_random_factory(seed):
    state = [seed]

    def nr():
        state[0] = (state[0] * 1103515245 + 12345) % 2147483648
        return state[0] // 65536

    return nr


def main():
    count, size, rounds = 10, 1000000, 10
    nr = next_random_factory(3036)
    cases = []
    for _ in range(count):
        nums = [1 + nr() % 3 for _ in range(size)]
        m = 3 + nr() % 8
        pattern = [nr() % 3 - 1 for _ in range(m)]
        cases.append((nums, pattern))
    check = 0
    for rnd in range(rounds):
        for nums, pattern in cases:
            check = (check * 31 + count_matching_subarrays(nums, pattern) + rnd) % 1000000007
    print(f"{count} cases of {size} heights, {rounds} rounds: checksum {check}")


main()
