# LeetCode #2949: Count Beautiful Substrings II -- bench mirror of
# beauty.kara (★): each prefix counted in a dict keyed by its balance and
# its vowels modulo the least `m` whose square `k` divides.


def beautiful_substrings(s, k):
    m = 1
    while m * m % k != 0:
        m += 1
    seen = {(0, 0): 1}
    balance = 0
    vowels = 0
    count = 0
    for c in s:
        if c in "aeiou":
            balance += 1
            vowels += 1
        else:
            balance -= 1
        key = (balance, vowels % m)
        before = seen.get(key, 0)
        count += before
        seen[key] = before + 1
    return count


seed = 2949


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count = 100
    rounds = 3
    cases = []
    for _ in range(count):
        text = "".join("abecidofug"[next_random() % 10] for _ in range(50000))
        k = 1 + next_random() % 1000
        cases.append((text, k))
    check = 0
    for rnd in range(rounds):
        for text, k in cases:
            check = (check * 31 + beautiful_substrings(text, k) + rnd) % 1000000007
    print(f"{count} strings of 50000 letters, {rounds} rounds: checksum {check}")


main()
