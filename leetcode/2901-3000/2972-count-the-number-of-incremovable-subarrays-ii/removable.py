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


def dented(n):
    v = []
    x = 0
    for _ in range(n):
        x += 1 + next_random() % 3
        v.append(x)
    at = next_random() % n
    v[at] = max(v[at] - 5, 1)
    return v


def main():
    print(f"{incremovable_subarray_count([1, 2, 3, 4])} {incremovable_subarray_count([6, 5, 7, 8])} {incremovable_subarray_count([8, 7, 6, 6])}")
    rising = list(range(1, 100001))
    drawn = [1 + (next_random() * 32768 + next_random()) % 1000000000 for _ in range(100000)]
    dent = dented(100000)
    print(f"{incremovable_subarray_count(rising)} {incremovable_subarray_count(drawn)} {incremovable_subarray_count(dent)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 60
        if next_random() % 3 == 2:
            nums = dented(n)
        else:
            top = [5, 20, 1000000000][next_random() % 3]
            nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        found = incremovable_subarray_count(nums)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"20000 random cases: {total} subarrays, checksum {check}")


main()
