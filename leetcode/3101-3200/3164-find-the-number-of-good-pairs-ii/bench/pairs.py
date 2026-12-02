# Mirror of pairs.kara's bench (the ★ arm): the values of nums1 that k
# divides tallied by quotient, and each distinct b of nums2 stepping
# through its multiples.


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def value(top, seed):
    return 1 + (next_random(seed) * 32768 + next_random(seed)) % top


def number_of_pairs(nums1, nums2, k):
    top = max(a // k for a in nums1)
    quotients = [0] * (top + 1)
    for a in nums1:
        if a % k == 0:
            quotients[a // k] += 1
    copies = [0] * (top + 1)
    for b in nums2:
        if b <= top:
            copies[b] += 1
    good = 0
    for b in range(1, top + 1):
        if copies[b] == 0:
            continue
        multiple = b
        while multiple <= top:
            good += copies[b] * quotients[multiple]
            multiple += b
    return good


def main():
    seed = [3164]
    cases = []
    tops = [1000000, 100000, 10000, 1000, 100]
    for c in range(10):
        nums1 = [value(1000000, seed) for _ in range(100000)]
        nums2 = [value(tops[c % 5], seed) for _ in range(100000)]
        cases.append((nums1, nums2, 1 + c % 2))
    total = 0
    check = 0
    for nums1, nums2, k in cases:
        pairs = number_of_pairs(nums1, nums2, k)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"10 cases of 100000 and 100000 values: {total} good pairs, checksum {check}")


main()
