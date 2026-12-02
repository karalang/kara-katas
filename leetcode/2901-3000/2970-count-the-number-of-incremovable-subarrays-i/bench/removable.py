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
    count, rounds = 2000, 3
    cases = []
    for _ in range(count):
        v = []
        x = 0
        for _ in range(50):
            x += 1 + next_random() % 2
            v.append(x)
        at = next_random() % 50
        v[at] = max(v[at] - 3, 1)
        cases.append(v)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            check = (check * 31 + incremovable_subarray_count(nums) + rnd) % 1000000007
    print(f"{count} lists of 50 numbers, {rounds} rounds: checksum {check}")


main()
