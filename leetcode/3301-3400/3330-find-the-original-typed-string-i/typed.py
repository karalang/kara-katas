# LeetCode #3330 -- the ★ arm in Python: the word itself, and one more
# possible original for each letter equal to the one before it.


def possible_string_count(word):
    b = word.encode()
    count = 1
    for i in range(1, len(b)):
        if b[i] == b[i - 1]:
            count += 1
    return count


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(seed, n, top):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[next_random(seed) % top] for _ in range(n))


def fmt(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"


def main():
    examples = ["abbcccc", "abcd", "aaaa", "z", "aabb"]
    print(fmt([possible_string_count(w) for w in examples]))
    seed = [3330]
    big = ["q" * 100, "ab" * 50, random_word(seed, 100, 2)]
    print(fmt([possible_string_count(w) for w in big]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 100
        top = 1 + next_random(seed) % 26
        count = possible_string_count(random_word(seed, n, top))
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"2000 random words: sum {total}, checksum {check}")


main()
