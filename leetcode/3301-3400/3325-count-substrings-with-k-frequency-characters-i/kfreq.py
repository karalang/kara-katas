# LeetCode #3325 -- the ★ arm in Python: one sliding window; for each end,
# the start moves on while the end's letter occurs k times in the window,
# and every start before it is counted.


def number_of_substrings(s, k):
    b = s.encode()
    count = [0] * 26
    left = 0
    total = 0
    for c in b:
        count[c - 97] += 1
        while count[c - 97] >= k:
            count[b[left] - 97] -= 1
            left += 1
        total += left
    return total


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(seed, n, top):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[next_random(seed) % top] for _ in range(n))


def fmt(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


def main():
    examples = [("abacb", 2), ("abcde", 1), ("aaaa", 1), ("aab", 3), ("abcdefghijklmnopqrstuvwxyz", 2)]
    print(fmt([number_of_substrings(s, k) for s, k in examples]))
    seed = [3325]
    big = [("a" * 3000, 3000)]
    big.append((random_word(seed, 3000, 3), 2))
    big.append((random_word(seed, 3000, 26), 100))
    print(fmt([number_of_substrings(s, k) for s, k in big]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 60
        top = 1 + next_random(seed) % 26
        s = random_word(seed, n, top)
        k = 1 + next_random(seed) % n
        count = number_of_substrings(s, k)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"2000 random words: sum {total}, checksum {check}")


main()
