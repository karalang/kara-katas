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


def fold(check, answers):
    for a in answers:
        check = (check * 31 + a) % 1000000007
    return check


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{show(max_hamming_distances([9, 12, 9, 11], 4))} {show(max_hamming_distances([3, 4, 6, 10], 4))}")
    wide = []
    for _ in range(2000):
        a = next_random()
        b = next_random()
        wide.append((a * 4 + b % 4) % 131072)
    far = max_hamming_distances(wide, 17)
    print(f"17 bits: answer sum {sum(far)}, checksum {fold(0, far)}")
    check = 0
    for _ in range(2000):
        m = 1 + next_random() % 6
        n = 2 + next_random() % (min(12, 1 << m) - 1)
        nums = [next_random() % (1 << m) for _ in range(n)]
        check = fold(check, max_hamming_distances(nums, m))
    print(f"2000 random arrays: checksum {check}")


main()
