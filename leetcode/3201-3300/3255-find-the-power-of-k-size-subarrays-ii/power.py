# LeetCode #3255 -- a sliding count of the neighbour pairs in the window
# that step up by one, as in power.kara.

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


def fold(results):
    check = 0
    for r in results:
        check = (check * 31 + r + 2) % 1000000007
    return f"({sum(1 for r in results if r >= 0)}, {check})"


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [([1, 2, 3, 4, 3, 2, 5], 3), ([2, 2, 2, 2, 2], 4), ([3, 2, 3, 2, 3, 2], 2), ([5, 1, 9], 1), ([4, 5, 6, 7], 4)]
    for nums, k in examples:
        print(show(results_array(nums, k)))
    up = list(range(1, 100001))
    down = list(range(100000, 0, -1))
    runs = random_runs(100000)
    print(f"{fold(results_array(up, 50000))} {fold(results_array(down, 2))} {fold(results_array(runs, 1))} {fold(results_array(runs, 5))} {fold(results_array(runs, 100000))}")
    powered = check = 0
    for _ in range(3000):
        n = 1 + next_random() % 40
        k = 1 + next_random() % n
        results = results_array(random_runs(n), k)
        check2 = 0
        for r in results:
            check2 = (check2 * 31 + r + 2) % 1000000007
        powered += sum(1 for r in results if r >= 0)
        check = (check * 31 + check2) % 1000000007
    print(f"3000 random arrays: {powered} windows with a power, checksum {check}")


main()
