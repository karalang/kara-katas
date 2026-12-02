# LeetCode #1869: Longer Contiguous Segments of Ones than Zeros -- the bench
# in Python: the same ★ algorithm and workload as check_zero_ones.kara.


def check_zero_ones(s):
    longest = [0, 0]
    run = 0
    last = " "
    for c in s:
        run = run + 1 if c == last else 1
        last = c
        digit = 1 if c == "1" else 0
        longest[digit] = max(longest[digit], run)
    return longest[1] > longest[0]


seed = 1869


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    strings = []
    for _ in range(1000):
        lean = 1 + next_random() % 9
        strings.append("".join("1" if next_random() % 10 < lean else "0" for _ in range(100)))
    check = 0
    for call in range(1000000):
        yes = check_zero_ones(strings[(check * 7 + call) % 1000])
        check = (check * 31 + (2 if yes else 1)) % 1000000007
    print(f"1000000 calls: checksum {check}")


main()
