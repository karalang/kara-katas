# Mirror of pairs.kara (the ★ arm): the values of nums1 that k divides
# tallied by quotient, and each distinct b of nums2 stepping through its
# multiples.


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
    tops = [1000000] * 100000
    ones = [1] * 100000
    thousands = [1000] * 1000
    answers = [
        number_of_pairs([1, 3, 4], [1, 3, 4], 1),
        number_of_pairs([1, 2, 4, 12], [2, 4], 3),
        number_of_pairs(tops, ones, 1),
        number_of_pairs(thousands, [1, 1000], 1000),
    ]
    print("[" + ", ".join(map(str, answers)) + "]")
    seed = [3164]
    line = []
    for top1, top2, k, step in [(1000000, 1000, 1, 1), (1000000, 1000000, 1, 1), (142857, 100, 7, 7)]:
        nums1 = [step * value(top1, seed) for _ in range(100000)]
        nums2 = [value(top2, seed) for _ in range(100000)]
        line.append(number_of_pairs(nums1, nums2, k))
    print("[" + ", ".join(map(str, line)) + "]")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 20
        m = 1 + next_random(seed) % 20
        nums1 = [1 + next_random(seed) % 60 for _ in range(n)]
        nums2 = [1 + next_random(seed) % 60 for _ in range(m)]
        k = 1 + next_random(seed) % 5
        pairs = number_of_pairs(nums1, nums2, k)
        total += pairs
        check = (check * 31 + pairs) % 1000000007
    print(f"3000 random cases: {total} good pairs, checksum {check}")


main()
