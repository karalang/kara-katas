# LeetCode #3289 -- Python mirror of sneaky.kara: a count for every value
# from 0 to n - 1, taken in one pass; the two values counted twice are
# the answer, in rising order.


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


def show(values):
    return "[" + ", ".join(show(v) if isinstance(v, list) else str(v) for v in values) + "]"


def main():
    global seed
    examples = [[0, 1, 1, 0], [0, 3, 2, 1, 3, 2], [7, 1, 5, 4, 3, 4, 6, 0, 9, 5, 8, 2], [1, 0, 1, 0]]
    print(show([sneaky_sorted(nums) for nums in examples]))
    seed = 3289
    top = list(range(100)) + [98, 99]
    big = [top, sneaky_of(100), sneaky_of(100)]
    print(show([sneaky_sorted(nums) for nums in big]))
    total = 0
    check = 0
    for _ in range(3000):
        n = 2 + next_random() % 99
        pair = sneaky_sorted(sneaky_of(n))
        total += pair[0] + pair[1]
        check = (check * 31 + pair[0] * 101 + pair[1]) % 1000000007
    print(f"3000 random arrays: value sum {total}, checksum {check}")


main()
