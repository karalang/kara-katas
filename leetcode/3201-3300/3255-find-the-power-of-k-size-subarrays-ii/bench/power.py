# LeetCode #3255 benchmark -- a sliding count of the neighbour pairs in
# the window that step up by one, as in power.kara.

seed = 3255


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def results_array(nums, k):
    n = len(nums)

    def step(j):
        return 1 if nums[j] == nums[j - 1] + 1 else 0

    good = sum(step(j) for j in range(1, k))
    results = [nums[k - 1] if good == k - 1 else -1]
    for end in range(k, n):
        good += step(end)
        good -= step(end - k + 1)
        results.append(nums[end] if good == k - 1 else -1)
    return results


def random_runs(n):
    nums = [1 + next_random() % 100000]
    while len(nums) < n:
        last = nums[-1]
        if next_random() % 4 != 0 and last < 100000:
            nums.append(last + 1)
        else:
            nums.append(1 + next_random() % 100000)
    return nums


def main():
    # 64 arrays of 100000 values in runs, the constraints' most, each with
    # k from 1 to 8, all drawn before any is answered
    cases = []
    for _ in range(64):
        nums = random_runs(100000)
        cases.append((nums, 1 + next_random() % 8))
    powered = check = 0
    for nums, k in cases:
        for r in results_array(nums, k):
            if r >= 0:
                powered += 1
            check = (check * 31 + r + 2) % 1000000007
    print(f"64 arrays of 100000 values: {powered} windows with a power, checksum {check}")


main()
