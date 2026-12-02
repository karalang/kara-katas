# LeetCode #1860: Incremental Memory Leak -- the bench in Python: the ★ arm
# over 6000 calls on 1000 pairs of sticks of up to 2^31 - 1 bits, built
# once, each call's pair drawn from the checksum so far.


def mem_leak(memory1, memory2):
    first, second = memory1, memory2
    i = 1
    while True:
        if first >= second:
            if first < i:
                break
            first -= i
        else:
            if second < i:
                break
            second -= i
        i += 1
    return [i, first, second]


seed = 1860


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def main():
    pairs = []
    for _ in range(1000):
        a = wide_random() % 2147483648
        b = wide_random() % 2147483648
        pairs.append((a, b))
    check = 0
    for call in range(6000):
        a, b = pairs[(check * 7 + call) % 1000]
        for x in mem_leak(a, b):
            check = (check * 31 + x) % 1000000007
    print(f"6000 calls: checksum {check}")


main()
