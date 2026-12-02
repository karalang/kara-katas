# LeetCode #1876: Substrings of Size Three with Distinct Characters -- the
# bench in Python: the same ★ algorithm and workload as
# count_good_substrings.kara.


def count_good_substrings(s):
    good = 0
    for i in range(len(s) - 2):
        a, b, c = s[i], s[i + 1], s[i + 2]
        if a != b and b != c and a != c:
            good += 1
    return good


seed = 1876


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    strings = []
    for _ in range(1000):
        letters = 2 + next_random() % 25
        strings.append("".join(chr(97 + next_random() % letters) for _ in range(100)))
    check = 0
    for call in range(1000000):
        good = count_good_substrings(strings[(check * 7 + call) % 1000])
        check = (check * 31 + good + 1) % 1000000007
    print(f"1000000 calls: checksum {check}")


main()
