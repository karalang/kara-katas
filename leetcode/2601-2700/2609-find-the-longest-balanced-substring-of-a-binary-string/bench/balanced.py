"""LeetCode #2609: Find the Longest Balanced Substring of a Binary String
-- the ★ arm in Python, benched: the same one pass over the runs, and the
same workload as balanced.kara."""


def find_the_longest_balanced_substring(s):
    zeros = ones = best = 0
    previous = " "
    for c in s:
        if c == "0":
            if previous == "1":
                zeros = ones = 0
            zeros += 1
        else:
            ones += 1
            best = max(best, 2 * min(zeros, ones))
        previous = c
    return best


def main():
    seed = 2609

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    n = 200000
    digits = []
    digit = "0"
    while len(digits) < n:
        run = next_random() % 20 + 1
        digits.extend(digit * min(run, n - len(digits)))
        digit = "1" if digit == "0" else "0"
    check = 0
    for p in range(100):
        for _ in range(10):
            hi = next_random()
            i = (hi * 32768 + next_random()) % n
            digits[i] = "1" if digits[i] == "0" else "0"
        s = "".join(digits)
        check = (check * 31 + find_the_longest_balanced_substring(s) + p) % 1000000007
    print(f"100 passes over 200000 digits: checksum {check}")


if __name__ == "__main__":
    main()
