# LeetCode #2562: Find the Array Concatenation Value -- Python mirror of
# the ★ arm (concat.kara): two pointers from the ends, each pair joined by
# shifting the first left by the last one's digits.


def shift(x):
    p = 10
    while p <= x:
        p *= 10
    return p


def find_the_array_conc_val(nums):
    value = 0
    i, j = 0, len(nums) - 1
    while i < j:
        value += nums[i] * shift(nums[j]) + nums[j]
        i += 1
        j -= 1
    if i == j:
        value += nums[i]
    return value


seed = 2562


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


fixed = [
    [7, 52, 2, 4],
    [5, 14, 13, 8, 12],
    [9],
    [10000, 10000],
    [1, 10, 100, 1000, 10000],
    [10, 1],
    [3, 30, 300],
]
for nums in fixed:
    print(f"[{', '.join(map(str, nums))}] -> {find_the_array_conc_val(nums)}")
for count, most, top in [(2000, 10, 100), (20, 1000, 10000)]:
    total = 0
    check = 0
    for _ in range(count):
        n = next_random() % most + 1
        nums = [next_random() % top + 1 for _ in range(n)]
        answer = find_the_array_conc_val(nums)
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")
