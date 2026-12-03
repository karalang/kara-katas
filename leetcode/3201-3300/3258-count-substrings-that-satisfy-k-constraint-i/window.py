# LeetCode #3258 -- Python mirror of the starred arm: a sliding window
# that keeps a count of each digit and drops digits from its left while
# both counts are over k; every left end inside it counts.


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
    return "".join("1" if next_random() % one_in == 0 else "0" for _ in range(count))


def main():
    cases = [("10101", 1), ("1010101", 2), ("11111", 1), ("0", 1), ("0110", 4), ("000111", 1)]
    answers = [count_k_constraint_substrings(s, k) for s, k in cases]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    alternate = "10" * 25
    zeros = "0" * 50
    random = digits_of(50, 2)
    print(f"[{count_k_constraint_substrings(alternate, 1)}, {count_k_constraint_substrings(zeros, 1)}, {count_k_constraint_substrings(random, 3)}, {count_k_constraint_substrings(random, 10)}]")
    total = check = 0
    for _ in range(3000):
        count = 1 + next_random() % 50
        one_in = 1 + next_random() % 4
        k = 1 + next_random() % count
        s = digits_of(count, one_in)
        substrings = count_k_constraint_substrings(s, k)
        total += substrings
        check = (check * 31 + substrings * count + k) % 1000000007
    print(f"3000 random strings: substring sum {total}, checksum {check}")


main()
