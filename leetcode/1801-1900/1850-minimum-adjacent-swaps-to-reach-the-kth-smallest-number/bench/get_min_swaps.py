# LeetCode #1850: Minimum Adjacent Swaps to Reach the Kth Smallest Number
# -- the bench in Python: the ★ arm over 5 * 10^4 calls on ten strings of 1000
# random digits, built once, each call's string and k, from 1 to 1000,
# drawn from the checksum so far. Each call is handed the string itself,
# not a copy.


def next_permutation(digits):
    n = len(digits)
    i = n - 2
    while digits[i] >= digits[i + 1]:
        i -= 1
    j = n - 1
    while digits[j] <= digits[i]:
        j -= 1
    digits[i], digits[j] = digits[j], digits[i]
    digits[i + 1:] = digits[i + 1:][::-1]


def get_min_swaps(num, k):
    start = list(num)
    target = start[:]
    for _ in range(k):
        next_permutation(target)
    current = start
    swaps = 0
    for i in range(len(current)):
        j = i
        while current[j] != target[i]:
            j += 1
        while j > i:
            current[j], current[j - 1] = current[j - 1], current[j]
            j -= 1
            swaps += 1
    return swaps


seed = 1850


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


nums = ["".join(str(next_random() % 10) for _ in range(1000)) for _ in range(10)]
check = 0
for call in range(50000):
    k = 1 + (check + call) % 1000
    check = (check * 31 + get_min_swaps(nums[(check * 7 + call) % 10], k)) % 1000000007
print(f"50000 calls: checksum {check}")
