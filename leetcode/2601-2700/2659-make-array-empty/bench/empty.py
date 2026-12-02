# LeetCode #2659: Make Array Empty -- the ★ arm in Python, benched: the
# places sorted by their numbers, a trip round the array counted for every
# step backwards, and the same workload as empty.kara.

seed = 2659


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def count_operations_to_empty_array(nums):
    n = len(nums)
    order = sorted(range(n), key=lambda i: nums[i])
    ops = n
    for i in range(1, n):
        if order[i] < order[i - 1]:
            ops += n - i
    return ops


def main():
    n = 200000
    nums = [7 * x - 100000 for x in range(n)]
    for i in range(n - 1, 0, -1):
        j = place(i + 1)
        nums[i], nums[j] = nums[j], nums[i]
    check = 0
    for p in range(30):
        for _ in range(100):
            i = place(n)
            j = place(n)
            nums[i], nums[j] = nums[j], nums[i]
        answer = count_operations_to_empty_array(nums)
        check = (check * 1009 + answer + p) % 1000000007
    print(f"30 passes over 200000 numbers: checksum {check}")


main()
