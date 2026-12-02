# LeetCode #2950: Number of Divisible Substrings -- mirror of
# divisible.kara (★): every start, the substring grown one letter at a
# time with its mapped sum kept as it goes.


def mapped(c):
    groups = [2, 3, 3, 3, 3, 3, 3, 3, 3]
    at = ord(c) - ord("a")
    digit = 1
    while at >= groups[digit - 1]:
        at -= groups[digit - 1]
        digit += 1
    return digit


def count_divisible_substrings(word):
    values = [mapped(c) for c in word]
    n = len(values)
    count = 0
    for start in range(n):
        total = 0
        for end in range(start, n):
            total += values[end]
            if total % (end - start + 1) == 0:
                count += 1
    return count


seed = 2950


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_word(n, kinds):
    return "".join("abcdefghijklmnopqrstuvwxyz"[next_random() % kinds] for _ in range(n))


def main():
    print(f"{count_divisible_substrings('asdf')} {count_divisible_substrings('bdh')} {count_divisible_substrings('abcd')}")
    long = random_word(2000, 26)
    flat = "z" * 2000
    print(f"{count_divisible_substrings(long)} {count_divisible_substrings(flat)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 200
        kinds = [2, 8, 26][next_random() % 3]
        word = random_word(n, kinds)
        found = count_divisible_substrings(word)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"2000 random cases: {total} divisible, checksum {check}")


main()
