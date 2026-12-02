# LeetCode #2970: Count the Number of Incremovable Subarrays I -- Python
# mirror of removable.kara (★): every subarray tried, and the numbers
# left around it read in order to see that each is above the one before.


def incremovable_subarray_count(nums):
    n = len(nums)
    count = 0
    for i in range(n):
        for j in range(i, n):
            last = 0
            rising = True
            for t in range(n):
                if i <= t <= j:
                    continue
                if nums[t] <= last:
                    rising = False
                    break
                last = nums[t]
            if rising:
                count += 1
    return count


seed = 2970


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{incremovable_subarray_count([1, 2, 3, 4])} {incremovable_subarray_count([6, 5, 7, 8])} {incremovable_subarray_count([8, 7, 6, 6])}")
    rising = list(range(1, 51))
    falling = list(range(50, 0, -1))
    drawn = [1 + next_random() % 50 for _ in range(50)]
    print(f"{incremovable_subarray_count(rising)} {incremovable_subarray_count(falling)} {incremovable_subarray_count(drawn)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 50
        kind = next_random() % 3
        if kind == 2:
            v = []
            x = 0
            for _ in range(n):
                x += 1 + next_random() % 2
                v.append(x)
            at = next_random() % n
            v[at] = max(v[at] - 3, 1)
            nums = v
        else:
            top = [5, 20, 50][next_random() % 3]
            nums = [1 + next_random() % top for _ in range(n)]
        found = incremovable_subarray_count(nums)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"2000 random cases: {total} subarrays, checksum {check}")


main()
