"""LeetCode #2609: Find the Longest Balanced Substring of a Binary String
-- the Python mirror of the ★ arm: one pass keeping the last run of
zeros and the run of ones after it, twice the shorter the best there."""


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    fixed = ["01000111", "00111", "111", "0", "10", "0110001111", "000011", "0" * 25 + "1" * 25]
    for s in fixed:
        print(f"{s} -> {find_the_longest_balanced_substring(s)}")
    seed = [2609]
    for count, most in [(2000, 16), (3, 50)]:
        total = 0
        check = 0
        for _ in range(count):
            digits = []
            if count == 3:
                digit = "0" if next_random(seed) % 2 == 0 else "1"
                while len(digits) < most:
                    run = next_random(seed) % 8 + 1
                    digits.extend(digit * min(run, most - len(digits)))
                    digit = "1" if digit == "0" else "0"
            else:
                n = next_random(seed) % most + 1
                for _ in range(n):
                    digits.append("0" if next_random(seed) % 2 == 0 else "1")
            answer = find_the_longest_balanced_substring("".join(digits))
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} strings of up to {most} digits: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
