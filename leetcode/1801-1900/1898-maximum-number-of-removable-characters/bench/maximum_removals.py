# LeetCode #1898: Maximum Number of Removable Characters --
# the bench in Python: the ★ arm over 100 calls on 20 strings of 10^5
# random letters, each with a removal order of all but one place, built
# once, each call's case drawn from the checksum so far.


def maximum_removals(s, p, removable):
    turn = [len(removable)] * len(s)
    for i, r in enumerate(removable):
        turn[r] = i

    def keeps(k):
        j = 0
        for i in range(len(s)):
            if j < len(p) and turn[i] >= k and s[i] == p[j]:
                j += 1
        return j == len(p)

    lo, hi = 0, len(removable)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if keeps(mid):
            lo = mid
        else:
            hi = mid - 1
    return lo


seed = 1898


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    for c in range(20):
        # 10^5 letters of the alphabet at random, `p` every 50th of them,
        # and every place but the last of a random order removed
        s = "".join(chr(97 + next_random() % 26) for _ in range(100000))
        p = s[::50]
        order = list(range(100000))
        for i in range(99999, 0, -1):
            j = next_random() % (i + 1)
            order[i], order[j] = order[j], order[i]
        order.pop()
        cases.append((s, p, order))
    check = 0
    for call in range(100):
        s, p, order = cases[(check * 7 + call) % 20]
        check = (check * 31 + maximum_removals(s, p, order)) % 1000000007
    print(f"100 calls: checksum {check}")


main()
