# LeetCode #3333 -- the ★ arm in Python: the word cut into runs; the
# product of the run lengths, less the choices shorter than `k`, counted
# by a table of the letters past one per run, read from prefix sums.

MOD = 1000000007


def possible_string_count(word, k):
    runs = []
    length = 1
    for i in range(1, len(word)):
        if word[i] == word[i - 1]:
            length += 1
        else:
            runs.append(length)
            length = 1
    runs.append(length)
    total = 1
    for r in runs:
        total = total * r % MOD
    m = len(runs)
    if m >= k:
        return total
    room = k - m
    ways = [0] * room
    ways[0] = 1
    for r in runs:
        prefix = [0] * (room + 1)
        for j in range(room):
            prefix[j + 1] = (prefix[j] + ways[j]) % MOD
        for j in range(room):
            low = max(0, j - r + 1)
            ways[j] = (prefix[j + 1] - prefix[low] + MOD) % MOD
    short = 0
    for w in ways:
        short = (short + w) % MOD
    return (total - short + MOD) % MOD


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_runs(seed, runs, longest):
    letters = "abcdefghijklmnopqrstuvwxyz"
    parts = []
    last = 0
    for _ in range(runs):
        at = (last + 1 + next_random(seed) % 25) % 26
        parts.append(letters[at] * (1 + next_random(seed) % longest))
        last = at
    return "".join(parts)


def main():
    examples = [("aabbccdd", 7), ("aabbccdd", 8), ("aaabbb", 3), ("a", 1), ("aaaa", 5)]
    answers = [possible_string_count(w, k) for w, k in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3333]
    big = ["q" * 500000, "ab" * 250000, random_runs(seed, 1999, 500), random_runs(seed, 1000, 500)]
    counts = [possible_string_count(w, 2000) for w in big]
    print("[" + ", ".join(str(c) for c in counts) + "]")
    total = 0
    check = 0
    for _ in range(2000):
        runs = 1 + next_random(seed) % 12
        longest = 1 + next_random(seed) % 8
        word = random_runs(seed, runs, longest)
        k = 1 + next_random(seed) % (len(word) + 5)
        count = possible_string_count(word, k)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"2000 random words: sum {total}, checksum {check}")


main()
