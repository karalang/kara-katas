# LeetCode #1864: Minimum Number of Swaps to Make the Binary String
# Alternating -- the bench in Python: the same ★ algorithm and workload as
# min_swaps.kara.


def swaps_to(s, first):
    misplaced_ones = 0
    for i, c in enumerate(s):
        want = first if i % 2 == 0 else ("1" if first == "0" else "0")
        if c == "1" and want == "0":
            misplaced_ones += 1
    return misplaced_ones


def min_swaps(s):
    ones = sum(1 for c in s if c == "1")
    zeros = len(s) - ones
    if abs(ones - zeros) > 1:
        return -1
    if ones > zeros:
        return swaps_to(s, "1")
    if zeros > ones:
        return swaps_to(s, "0")
    return min(swaps_to(s, "0"), swaps_to(s, "1"))


seed = 1864


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    strings = []
    for k in range(100):
        chars = ["1"] * 500 + ["0"] * (500 - k % 2)
        for i in range(len(chars) - 1, 0, -1):
            j = next_random() % (i + 1)
            chars[i], chars[j] = chars[j], chars[i]
        strings.append("".join(chars))
    check = 0
    for call in range(100000):
        check = (check * 31 + min_swaps(strings[(check * 7 + call) % 100]) + 1) % 1000000007
    print(f"100000 calls: checksum {check}")


main()
