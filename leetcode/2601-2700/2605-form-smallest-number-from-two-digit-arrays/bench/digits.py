"""LeetCode #2605: Form Smallest Number From Two Digit Arrays -- the ★
arm in Python, benched: the same masks and the same workload as
digits.kara."""


def mask_of(digits):
    mask = 0
    for d in digits:
        mask |= 1 << d
    return mask


def lowest_digit(mask):
    d = 1
    while (mask >> d) & 1 == 0:
        d += 1
    return d


def min_number(nums1, nums2):
    a, b = mask_of(nums1), mask_of(nums2)
    if a & b:
        return lowest_digit(a & b)
    x, y = lowest_digit(a), lowest_digit(b)
    return min(x, y) * 10 + max(x, y)


def main():
    seed = 2605

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    pool = []
    for _ in range(4096):
        lst = []
        for d in range(1, 10):
            if next_random() % 3 == 0:
                lst.insert(next_random() % (len(lst) + 1), d)
        if not lst:
            lst.append(next_random() % 9 + 1)
        pool.append(lst)
    check = 0
    for p in range(10000000):
        i = next_random() % 4096
        j = next_random() % 4096
        check = (check * 31 + min_number(pool[i], pool[j]) + p) % 1000000007
    print(f"10000000 passes over 4096 digit lists: checksum {check}")


if __name__ == "__main__":
    main()
