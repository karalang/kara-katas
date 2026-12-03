# LeetCode #3258 -- a sliding window that keeps a count of each digit
# and drops digits from its left while both counts are over k; every
# left end inside it counts. The bench, in Python.


def count_k_constraint_substrings(s, k):
    digits = list(s)
    count = [0, 0]
    left = 0
    total = 0
    for right, c in enumerate(digits):
        count[1 if c == "1" else 0] += 1
        while count[0] > k and count[1] > k:
            count[1 if digits[left] == "1" else 0] -= 1
            left += 1
        total += right - left + 1
    return total


seed = 3258


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def digits_of(count, one_in):
    # each digit a 1 one time in one_in, else a 0
    return "".join("1" if next_random() % one_in == 0 else "0" for _ in range(count))


def main():
    # 200000 strings of 50 digits, the constraints' most, a 1 one time in
    # 1 to 4, each with k from 1 to 10, all drawn before any is answered
    cases = []
    for _ in range(200000):
        one_in = 1 + next_random() % 4
        s = digits_of(50, one_in)
        cases.append((s, 1 + next_random() % 10))
    total = check = 0
    for s, k in cases:
        substrings = count_k_constraint_substrings(s, k)
        total += substrings
        check = (check * 31 + substrings + k) % 1000000007
    print(f"200000 strings of 50 digits: substring sum {total}, checksum {check}")


main()
