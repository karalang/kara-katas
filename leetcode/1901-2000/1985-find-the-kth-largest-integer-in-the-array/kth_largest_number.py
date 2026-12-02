# LeetCode #1985: Find the Kth Largest Integer in the Array -- the ★ arm in Python


def kth_largest_number(nums, k):
    # the numbers sorted from the largest down without reading them as
    # integers, which 100 digits would overflow: with no leading zeros a
    # longer number is the larger, and two of one length compare as text
    s = sorted(nums, key=lambda x: (len(x), x), reverse=True)
    return s[k - 1]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_number(length):
    s = ""
    for i in range(length):
        low = 1 if i == 0 and length > 1 else 0
        s += str(low + next_random() % (10 - low))
    return s


def random_numbers(n, most):
    out = []
    for _ in range(n):
        length = 1 + next_random() % most
        out.append(random_number(length))
    return out


def brief(s):
    return s if len(s) <= 10 else f"{len(s)}:{s[:4]}..{s[-4:]}"


def main():
    global seed
    one = kth_largest_number(["3", "6", "7", "10"], 4)
    two = kth_largest_number(["2", "21", "12", "1"], 3)
    three = kth_largest_number(["0", "0"], 2)
    print(f"{one} {two} {three}")
    nines = "9" * 99
    edges = [
        kth_largest_number(["0"], 1),
        kth_largest_number(["99", "100", "98"], 1),
        kth_largest_number(["5", "5", "5", "4"], 3),
        kth_largest_number(["30", "4", "200", "1000"], 4),
        brief(kth_largest_number([nines + "8", nines + "9"], 2)),
    ]
    print(" ".join(edges))
    seed = 1985
    long = random_numbers(10000, 100)
    short = random_numbers(10000, 3)
    most = [
        brief(kth_largest_number(long, 1)),
        brief(kth_largest_number(long, 5000)),
        brief(kth_largest_number(long, 10000)),
        brief(kth_largest_number(short, 5000)),
    ]
    print(f"the most: {' '.join(most)}")
    zero = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        nums = random_numbers(n, 3)
        k = 1 + next_random() % n
        got = kth_largest_number(nums, k)
        if got == "0":
            zero += 1
        check = (check * 31 + int(got) + 1) % 1000000007
    print(f"3000 random cases: {zero} of zero, checksum {check}")


main()
