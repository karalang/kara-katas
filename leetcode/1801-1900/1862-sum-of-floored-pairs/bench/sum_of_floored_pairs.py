# LeetCode #1862: Sum of Floored Pairs -- the bench in Python: the ★ arm
# over 60 calls on 10 lists of 10^5 numbers up to 10^5, built once, each
# call's list drawn from the checksum so far. Each call is handed the list
# itself, not a copy.


def sum_of_floored_pairs(nums):
    top = max(nums)
    count = [0] * (top + 1)
    for x in nums:
        count[x] += 1
    below = [0] * (top + 2)
    for v in range(top + 1):
        below[v + 1] = below[v] + count[v]
    total = 0
    for d in range(1, top + 1):
        if count[d] == 0:
            continue
        k = 1
        while k * d <= top:
            hi = min(k * d + d, top + 1)
            total = (total + count[d] * k % 1000000007 * (below[hi] - below[k * d])) % 1000000007
            k += 1
    return total


seed = 1862


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def main():
    lists = [[1 + wide_random() % 100000 for _ in range(100000)] for _ in range(10)]
    check = 0
    for call in range(60):
        check = (check * 31 + sum_of_floored_pairs(lists[(check * 7 + call) % 10])) % 1000000007
    print(f"60 calls: checksum {check}")


main()
