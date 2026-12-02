# LeetCode #2972: Count the Number of Incremovable Subarrays II -- Python
# mirror of removable.kara (★): two pointers, the kept prefix growing and
# the first suffix start above its last number moving right with it.


def incremovable_subarray_count(nums):
    n = len(nums)
    a = 0
    while a + 1 < n and nums[a] < nums[a + 1]:
        a += 1
    if a == n - 1:
        return n * (n + 1) // 2
    k = n - 1
    while nums[k - 1] < nums[k]:
        k -= 1
    count = 0
    for i in range(a + 2):
        while i > 0 and k < n and nums[k] <= nums[i - 1]:
            k += 1
        count += n - k + 1
    return count


seed = 2972


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 200, 5
    cases = []
    for _ in range(count):
        v = []
        x = 0
        for _ in range(100000):
            x += 1 + next_random() % 3
            v.append(x)
        at = next_random() % 100000
        v[at] = max(v[at] - 5, 1)
        cases.append(v)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + incremovable_subarray_count(nums) % 1000000007 + rnd) % 1000000007
    print(f"{count} lists of 100000 numbers, {rounds} rounds: checksum {check}")


main()
