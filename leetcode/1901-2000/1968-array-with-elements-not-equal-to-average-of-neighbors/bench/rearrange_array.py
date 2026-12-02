# LeetCode #1968 bench: ten lists of 10^5 distinct values from 0 to 10^5,
# in random orders, drawn once; then 100 calls of the ★ arm, each on the
# list the checksum so far picks, the answer folded into the checksum.


def rearrange_array(nums):
    # sorted, then each pair after the first swapped, which zigzags the
    # values: every middle element is above both neighbours or below both,
    # so with distinct values none is their average
    a = sorted(nums)
    i = 1
    while i + 1 < len(a):
        a[i], a[i + 1] = a[i + 1], a[i]
        i += 2
    return a


seed = 1968


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


lists = []
for _ in range(10):
    pool = list(range(100001))
    for i in range(100000, 0, -1):
        j = next_random() % (i + 1)
        pool[i], pool[j] = pool[j], pool[i]
    lists.append(pool[:100000])
check = 0
for _ in range(100):
    a = rearrange_array(lists[check % 10])
    for x in a:
        check = (check * 31 + x) % 1000000007
print(f"100 calls: checksum {check}")
