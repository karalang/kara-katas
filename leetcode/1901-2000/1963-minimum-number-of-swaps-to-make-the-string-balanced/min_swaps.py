# LeetCode #1963: Minimum Number of Swaps to Make the String Balanced -- the ★ arm in Python


def min_swaps(s):
    open_ = 0
    unmatched = 0
    for c in s:
        if c == "[":
            open_ += 1
        elif open_ > 0:
            open_ -= 1
        else:
            unmatched += 1
    return (unmatched + 1) // 2


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_brackets(n):
    c = ["[" if i < n // 2 else "]" for i in range(n)]
    for i in range(n - 1, 0, -1):
        j = next_random() % (i + 1)
        c[i], c[j] = c[j], c[i]
    return "".join(c)


def main():
    global seed
    m = min_swaps
    print(m("][]["), m("]]][[["), m("[]"))
    print(m("]["), m("]][["), m("]]]][[[["), m("[[]]"), m("][[]"))
    seed = 1963
    backwards = "]" * 500000 + "[" * 500000
    pairs = "][" * 500000
    rnd = random_brackets(1000000)
    print(f"the most: {m(backwards)} {m(pairs)} {m(rnd)}")
    check = 0
    for _ in range(3000):
        n = 2 * (1 + next_random() % 8)
        s = random_brackets(n)
        check = (check * 31 + m(s)) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
