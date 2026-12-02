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
    count, rounds = 2000, 5
    cases = []
    for _ in range(count):
        nums = [1 + next_random() % 300 for _ in range(999)]
        k = next_random() % 6
        cases.append((nums, k))
    check = 0
    for rnd in range(rounds):
        for nums, k in cases:
            check = (check * 31 + fold(divide_array(nums, k)) + rnd) % 1000000007
    print(f"{count} arrays of 999 numbers, {rounds} rounds: checksum {check}")


main()
