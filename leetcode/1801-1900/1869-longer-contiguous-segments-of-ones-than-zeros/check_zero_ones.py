# LeetCode #1869: Longer Contiguous Segments of Ones than Zeros -- the ★ arm
# in Python


def check_zero_ones(s):
    # the longest run of each digit, and the run that ends at the current
    # place
    longest = [0, 0]
    run = 0
    last = " "
    for c in s:
        run = run + 1 if c == last else 1
        last = c
        digit = 1 if c == "1" else 0
        longest[digit] = max(longest[digit], run)
    return longest[1] > longest[0]


# ---- test harness ---------------------------------------------------------

seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def b(x):
    return "true" if x else "false"


def main():
    global seed
    print(f"{b(check_zero_ones('1101'))} {b(check_zero_ones('111000'))} {b(check_zero_ones('110100010'))}")
    print(" ".join(b(check_zero_ones(s)) for s in ["1", "0", "1010", "0011100", "000110111"]))
    mixed = "1" * 50 + "0" * 49 + "1"
    print(f"the most: {b(check_zero_ones('1' * 100))} {b(check_zero_ones('0' * 100))} {b(check_zero_ones(mixed))}")
    seed = 1869
    longer = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 20
        lean = 1 + next_random() % 9
        s = "".join("1" if next_random() % 10 < lean else "0" for _ in range(n))
        yes = check_zero_ones(s)
        if yes:
            longer += 1
        check = (check * 31 + (2 if yes else 1)) % 1000000007
    print(f"3000 random strings: {longer} with longer ones, checksum {check}")


main()
