# LeetCode #1985 bench: ten arrays of 10^4 numbers of 1 to 100 digits
# drawn once; then 300 calls of the ★ arm, each on the array and with the
# k the checksum so far picks, the answer's digits folded into the
# checksum.


def kth_largest_number(nums, k):
    # the numbers sorted from the largest down without reading them as
    # integers, which 100 digits would overflow: with no leading zeros a
    # longer number is the larger, and two of one length compare as text
    s = sorted(nums, key=lambda x: (len(x), x), reverse=True)
    return s[k - 1]


seed = 1985


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


sets = []
for _ in range(10):
    nums = []
    for _ in range(10000):
        length = 1 + next_random() % 100
        s = []
        for i in range(length):
            low = 1 if i == 0 and length > 1 else 0
            s.append(str(low + next_random() % (10 - low)))
        nums.append("".join(s))
    sets.append(nums)
check = 0
for _ in range(300):
    k = 1 + check % 10000
    answer = kth_largest_number(sets[check % 10], k)
    for b in answer.encode():
        check = (check * 31 + b) % 1000000007
print(f"300 calls: checksum {check}")
