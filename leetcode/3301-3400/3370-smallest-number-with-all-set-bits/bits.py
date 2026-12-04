# LeetCode #3370 -- the ★ arm in Python: the numbers whose binary is all
# 1s are 1, 3, 7, 15, ..., each twice the last and one more; the answer
# is the first of them no less than n.


def smallest_number(n):
    x = 1
    while x < n:
        x = 2 * x + 1
    return x


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # LeetCode's three examples and three more: 1, 1000 (the
    # constraints' most) and 512, just past 511
    print(f"[{', '.join(str(smallest_number(n)) for n in [5, 10, 3, 1, 1000, 512])}]")
    # every n from 1 to 1000, folded into a sum and a checksum
    total = 0
    check = 0
    for n in range(1, 1001):
        got = smallest_number(n)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"every n to 1000: sum {total}, checksum {check}")
    # 2000 random n from 1 to 1000
    seed = [3370]
    total = 0
    check = 0
    for _ in range(2000):
        got = smallest_number(1 + next_random(seed) % 1000)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random n: sum {total}, checksum {check}")


main()
