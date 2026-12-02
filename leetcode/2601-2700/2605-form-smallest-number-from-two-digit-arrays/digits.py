"""LeetCode #2605: Form Smallest Number From Two Digit Arrays -- the
Python mirror of the ★ arm: each list a mask of its digits, the lowest
common bit if there is one, else the two smallest digits."""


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def digits_of(mask):
    return [d for d in range(1, 10) if (mask >> (d - 1)) & 1]


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        ([4, 1, 3], [5, 7]),
        ([3, 5, 2, 6], [3, 1, 7]),
        ([1], [1]),
        ([9], [8]),
        ([9, 8], [7]),
        ([2, 6], [1, 6]),
    ]
    for nums1, nums2 in fixed:
        print(f"{show(nums1)}, {show(nums2)} -> {min_number(nums1, nums2)}")
    seed = [2605]
    total = 0
    check = 0
    for _ in range(3000):
        lists = []
        for _ in range(2):
            lst = []
            for d in range(1, 10):
                if next_random(seed) % 3 == 0:
                    lst.insert(next_random(seed) % (len(lst) + 1), d)
            if not lst:
                lst.append(next_random(seed) % 9 + 1)
            lists.append(lst)
        answer = min_number(lists[0], lists[1])
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"3000 random pairs: total {total}, checksum {check}")
    total = 0
    check = 0
    for mask in range(1, 512):
        s = digits_of(mask)
        answer = min_number(s, s)
        if mask != 511:
            answer += min_number(s, digits_of(511 ^ mask))
        total += answer
        check = (check * 31 + answer) % 1000000007
    print(f"511 sets against themselves and their complements: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
