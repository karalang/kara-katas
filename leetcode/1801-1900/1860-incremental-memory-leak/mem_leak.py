# LeetCode #1860: Incremental Memory Leak -- the ★ arm in Python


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


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide_random():
    high = next_random()
    return high * 32768 + next_random()


def show(v):
    return f"[{v[0]},{v[1]},{v[2]}]"


def main():
    global seed
    print(f"{show(mem_leak(2, 2))} {show(mem_leak(8, 11))}")
    print(f"{show(mem_leak(0, 0))} {show(mem_leak(1, 0))} {show(mem_leak(0, 1))} {show(mem_leak(3, 3))} {show(mem_leak(6, 0))} {show(mem_leak(5, 1000))}")
    most = 2147483647
    print(f"the most: {show(mem_leak(most, most))} {show(mem_leak(most, 0))} {show(mem_leak(0, most))}")
    seed = 1860
    check = 0
    for case in range(3000):
        if case % 3 == 0:
            a = next_random() % 51
            b = next_random() % 51
        else:
            a = wide_random() % 2147483648
            b = wide_random() % 2147483648
        for x in mem_leak(a, b):
            check = (check * 31 + x) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
