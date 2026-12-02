# LeetCode #3141 -- the ★ arm's mirror: m less the fewest bit flips from
# each value to the complement of some value, found by one breadth-first
# search over all 2^m masks from every complement at once.


def max_hamming_distances(nums, m):
    size = 1 << m
    full = size - 1
    flips = [-1] * size
    queue = []
    for x in nums:
        target = x ^ full
        if flips[target] == -1:
            flips[target] = 0
            queue.append(target)
    head = 0
    while head < len(queue):
        mask = queue[head]
        head += 1
        for bit in range(m):
            nxt = mask ^ (1 << bit)
            if flips[nxt] == -1:
                flips[nxt] = flips[mask] + 1
                queue.append(nxt)
    return [m - flips[x] for x in nums]


seed = 3141


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for width in range(14, 18):
        nums = []
        for _ in range(100000):
            a = next_random()
            b = next_random()
            nums.append((a * 32768 + b) % (1 << width))
        cases.append(nums)
    check = 0
    for _ in range(6):
        for nums in cases:
            for a in max_hamming_distances(nums, 17):
                check = (check * 31 + a) % 1000000007
    print(f"4 arrays of 100000 values of 17 bits, 6 rounds: checksum {check}")


main()
