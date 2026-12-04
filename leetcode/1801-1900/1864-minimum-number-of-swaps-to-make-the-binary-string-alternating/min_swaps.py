# LeetCode #1864: Minimum Number of Swaps to Make the Binary String Alternating -- the ★ arm in Python


def swaps_to(s, first):
    misplaced_ones = 0
    for i, c in enumerate(s):
        want = first if i % 2 == 0 else ("1" if first == "0" else "0")
        if c == "1" and want == "0":
            misplaced_ones += 1
    return misplaced_ones


def min_swaps(s):
    ones = s.count("1")
    zeros = len(s) - ones
    if abs(ones - zeros) > 1:
        return -1
    if ones > zeros:
        return swaps_to(s, "1")
    if zeros > ones:
        return swaps_to(s, "0")
    return min(swaps_to(s, "0"), swaps_to(s, "1"))


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    print(f"{min_swaps('111000')} {min_swaps('010')} {min_swaps('1110')}")
    print(" ".join(str(min_swaps(s)) for s in ["0", "1", "00", "1010", "0101", "11000", "110100"]))
    seed = 1864
    halves = "1" * 500 + "0" * 500
    alternating = "01" * 500
    chars = list(halves)
    for k in range(999, 0, -1):
        j = next_random() % (k + 1)
        chars[k], chars[j] = chars[j], chars[k]
    shuffled = "".join(chars)
    lopsided = "1" * 501 + "0" * 499
    print(f"the most: {min_swaps(halves)} {min_swaps(alternating)} {min_swaps(shuffled)} {min_swaps(lopsided)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        s = "".join("0" if next_random() % 2 == 0 else "1" for _ in range(n))
        check = (check * 31 + min_swaps(s) + 1) % 1000000007
    print(f"3000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
