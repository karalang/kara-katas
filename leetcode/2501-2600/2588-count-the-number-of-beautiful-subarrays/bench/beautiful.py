# LeetCode #2588: Count the Number of Beautiful Subarrays -- the ★ arm in
# Python, benched: the same prefix XORs counted in a dict and the same
# workload as beautiful.kara.

def beautiful_subarrays(nums):
    seen = {0: 1}
    prefix = 0
    count = 0
    for x in nums:
        prefix ^= x
        earlier = seen.get(prefix, 0)
        count += earlier
        seen[prefix] = earlier + 1
    return count


seed = 2588


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    return hi * 32768 + next_random()


def main():
    arrays = [[next_random() % 1024 for _ in range(100000)] for _ in range(4)]
    count = len(arrays)
    check = 0
    for pass_ in range(30):
        for a in range(count):
            at = wide() % 100000
            arrays[a][at] = next_random() % 1024
        start = check % count
        for i in range(count):
            check = (check * 31 + beautiful_subarrays(arrays[(start + i) % count]) + pass_) % 1000000007
    print(f"30 passes over 4 arrays of 100000 values: checksum {check}")


main()
