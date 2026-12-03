# LeetCode #3254 benchmark -- the run of consecutive ascending values
# ending at each index, as in power.kara.

seed = 3254


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def results_array(nums, k):
    results = []
    run = 0
    for i in range(len(nums)):
        run = run + 1 if i > 0 and nums[i] == nums[i - 1] + 1 else 1
        if i + 1 >= k:
            results.append(nums[i] if run >= k else -1)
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
    # 16000 arrays of 500 values in runs, the constraints' most, each with
    # k from 1 to 8, all drawn before any is answered
    cases = []
    for _ in range(16000):
        nums = random_runs(500)
        cases.append((nums, 1 + next_random() % 8))
    powered = check = 0
    for nums, k in cases:
        for r in results_array(nums, k):
            if r >= 0:
                powered += 1
            check = (check * 31 + r + 2) % 1000000007
    print(f"16000 arrays of 500 values: {powered} windows with a power, checksum {check}")


main()
