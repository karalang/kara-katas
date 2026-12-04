# LeetCode #3370 -- the bench in Python, the ★ arm: the numbers whose binary is all
# 1s are 1, 3, 7, 15, ..., each twice the last and one more; the answer
# is the first of them no less than n.


def smallest_number(n):
    x = 1
    while x < n:
        x = 2 * x + 1
    return x


# ---- the bench ---------------------------------------------------------

def main():
    # 9 * 10^6 values of n from 1 to 1000, the constraints' range, the
    # i-th 1 + (7919 i + the running sum % 10) % 1000, so no answer can
    # be worked out ahead of the one before
    total = 0
    check = 0
    for i in range(9000000):
        got = smallest_number(1 + (7919 * i + total % 10) % 1000)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"9000000 n: sum {total}, checksum {check}")


main()
