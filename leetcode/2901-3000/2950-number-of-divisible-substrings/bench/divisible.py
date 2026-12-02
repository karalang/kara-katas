# LeetCode #2950: Number of Divisible Substrings -- bench mirror of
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


def main():
    count = 20
    rounds = 2
    cases = ["".join("abcdefghijklmnopqrstuvwxyz"[next_random() % 26] for _ in range(2000)) for _ in range(count)]
    check = 0
    for rnd in range(rounds):
        for word in cases:
            check = (check * 31 + count_divisible_substrings(word) + rnd) % 1000000007
    print(f"{count} words of 2000 letters, {rounds} rounds: checksum {check}")


main()
