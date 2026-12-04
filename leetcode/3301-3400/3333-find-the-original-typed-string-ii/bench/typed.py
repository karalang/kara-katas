# LeetCode #3333 -- the bench, in Python, the same as typed.kara: the word cut into runs; the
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
    # 36 words of up to 500000 letters, the constraints' most, with `k`
    # 2000, the most, all drawn before any is answered: 20 to 1999 runs,
    # each of 1 to 500000 / runs letters
    seed = [3333]
    words = []
    for _ in range(36):
        runs = 20 + next_random(seed) % 1980
        words.append(random_runs(seed, runs, 500000 // runs))
    total = 0
    check = 0
    for word in words:
        count = possible_string_count(word, 2000)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"{len(words)} words of up to 500000 letters: sum {total}, checksum {check}")


main()
