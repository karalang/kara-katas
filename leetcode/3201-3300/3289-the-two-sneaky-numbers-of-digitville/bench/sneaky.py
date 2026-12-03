# LeetCode #3289 -- the bench, in Python, the same as sneaky.kara: a
# count for every value from 0 to n - 1, taken in one pass; the two
# values counted twice are the answer, in rising order.


def get_sneaky_numbers(nums):
    n = len(nums) - 2
    count = [0] * n
    for x in nums:
        count[x] += 1
    return [v for v in range(n) if count[v] == 2]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def sneaky_of(n):
    nums = list(range(n))
    a = next_random() % n
    b = next_random() % n
    while b == a:
        b = next_random() % n
    nums.append(a)
    nums.append(b)
    for i in range(len(nums) - 1, 0, -1):
        j = next_random() % (i + 1)
        nums[i], nums[j] = nums[j], nums[i]
    return nums


def sneaky_sorted(nums):
    return sorted(get_sneaky_numbers(nums))


def main():
    global seed
    # 150000 arrays with n = 100, the constraints' most, all drawn before
    # any is answered
    seed = 3289
    arrays = [sneaky_of(100) for _ in range(150000)]
    total = 0
    check = 0
    for nums in arrays:
        pair = sneaky_sorted(nums)
        total += pair[0] + pair[1]
        check = (check * 31 + pair[0] * 101 + pair[1]) % 1000000007
    print(f"150000 arrays of 102 values: value sum {total}, checksum {check}")


main()
