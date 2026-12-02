# LeetCode #1946 bench: ten strings of 10^5 random digits and ten random
# `change` lists built once, then 300 calls of the ★ arm, each on the
# string and list the checksum so far picks, its answer folded in.


def maximum_number(num, change):
    # one pass: the substring opens at the first digit `change` raises and
    # closes for good at the first one after it that `change` lowers
    out = []
    opened = closed = False
    for c in num:
        d = ord(c) - 48
        to = change[d]
        if not opened and to > d:
            opened = True
        elif opened and to < d:
            closed = True
        out.append(chr(48 + to) if opened and not closed else c)
    return "".join(out)


seed = 1946


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    nums, changes = [], []
    for _ in range(10):
        nums.append("".join(chr(48 + next_random() % 10) for _ in range(100000)))
        changes.append([next_random() % 10 for _ in range(10)])
    check = 0
    for _ in range(300):
        got = maximum_number(nums[check % 10], changes[check // 10 % 10])
        for b in got.encode():
            check = (check * 31 + (b - 48) + 1) % 1000000007
    print(f"300 calls: checksum {check}")


main()
