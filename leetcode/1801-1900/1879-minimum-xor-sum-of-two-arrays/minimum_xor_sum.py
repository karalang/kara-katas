# LeetCode #1879: Minimum XOR Sum of Two Arrays -- the ★ arm in Python


def minimum_xor_sum(nums1, nums2):
    n = len(nums1)
    full = 1 << n
    best = [float("inf")] * full
    best[0] = 0
    for mask in range(1, full):
        i = bin(mask).count("1") - 1
        for j in range(n):
            if mask & (1 << j):
                best[mask] = min(best[mask], best[mask ^ (1 << j)] + (nums1[i] ^ nums2[j]))
    return best[full - 1]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{minimum_xor_sum([1, 2], [2, 3])} {minimum_xor_sum([1, 0, 3], [5, 3, 4])}")
    print(" ".join(str(minimum_xor_sum(a, b)) for a, b in [([7], [7]), ([5, 9, 12], [12, 5, 9]), ([0, 0], [10000000, 10000000]), ([1, 2, 4], [6, 5, 3])]))
    seed = 1879
    left = []
    right = []
    for _ in range(14):
        left.append(next_random() % 10000001)
        right.append(next_random() % 10000001)
    powers = [1 << k for k in range(14)]
    reversed_ = powers[::-1]
    doubles = [1 << k for k in range(1, 15)]
    print(f"the most: {minimum_xor_sum(left, right)} {minimum_xor_sum(powers, reversed_)} {minimum_xor_sum(powers, doubles)}")
    check = 0
    zero = 0
    for _ in range(3000):
        n = 1 + next_random() % 7
        a = []
        b = []
        for _ in range(n):
            a.append(next_random() % 64)
            b.append(next_random() % 64)
        s = minimum_xor_sum(a, b)
        if s == 0:
            zero += 1
        check = (check * 31 + s) % 1000000007
    print(f"3000 random cases: {zero} at zero, checksum {check}")


if __name__ == "__main__":
    main()
