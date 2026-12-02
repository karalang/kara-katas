# LeetCode #1855: Maximum Distance Between a Pair of Values -- the bench in
# Python: the ★ arm over 400 calls on 20 lists of 10^5 numbers, built once,
# each falling from 10^5 by 0 to 1 a step for the first ten and by 0 to 2
# for the rest, each call's two lists drawn from the checksum so far. Each
# call is handed the lists themselves, not copies.


def max_distance(nums1, nums2):
    best = 0
    i = 0
    j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] > nums2[j]:
            i += 1
        else:
            best = max(best, j - i)
            j += 1
    return best


seed = 1855


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for l in range(20):
    step = 2 if l < 10 else 3
    v = []
    at = 100000
    for _ in range(100000):
        at = max(at - next_random() % step, 1)
        v.append(at)
    lists.append(v)
check = 0
for call in range(400):
    a = (check + call) % 20
    b = (check * 7 + call) % 20
    check = (check * 31 + max_distance(lists[a], lists[b])) % 1000000007
print(f"400 calls: checksum {check}")
