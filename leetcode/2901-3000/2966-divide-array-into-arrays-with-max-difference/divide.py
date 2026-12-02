# LeetCode #2966: Divide Array Into Arrays With Max Difference -- Python
# mirror of divide.kara (★): sorted, then cut into threes in order,
# failing if some three neighbours spread more than k.


def divide_array(nums, k):
    s = sorted(nums)
    arrays = []
    for i in range(0, len(s), 3):
        if s[i + 2] - s[i] > k:
            return []
        arrays.append(s[i:i + 3])
    return arrays


seed = 2966


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(arrays):
    check = len(arrays)
    for a in arrays:
        for x in a:
            check = (check * 31 + x) % 1000000007
    return check


def main():
    print(f"{divide_array([1, 3, 4, 8, 7, 9, 3, 5, 1], 2)} {divide_array([2, 4, 2, 2, 5, 2], 2)}")
    print(f"{divide_array([4, 2, 9, 8, 2, 12, 7, 12, 10, 5, 8, 5, 5, 7, 9, 2, 5, 11], 14)}")
    big = [1 + (next_random() * 32768 + next_random()) % 20000 for _ in range(99999)]
    tight = divide_array(big, 1)
    loose = divide_array(big, 3)
    print(f"{len(tight)} {fold(tight)} {len(loose)} {fold(loose)}")
    divided = 0
    check = 0
    for _ in range(20000):
        n = 3 * (1 + next_random() % 20)
        top = [10, 100, 100000][next_random() % 3]
        nums = [1 + (next_random() * 32768 + next_random()) % top for _ in range(n)]
        k = (next_random() * 32768 + next_random()) % [4, 31, 100001][next_random() % 3]
        arrays = divide_array(nums, k)
        if arrays:
            divided += 1
        check = (check * 31 + fold(arrays)) % 1000000007
    print(f"20000 random cases: {divided} divided, checksum {check}")


main()
