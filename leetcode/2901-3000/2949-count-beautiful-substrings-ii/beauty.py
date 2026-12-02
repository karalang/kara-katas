# LeetCode #2949: Count Beautiful Substrings II -- mirror of beauty.kara
# (★): each prefix counted in a dict keyed by its balance of vowels less
# consonants and its vowels modulo the least `m` whose square `k`
# divides.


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


def random_text(n, kinds):
    return "".join("abecidofug"[next_random() % kinds] for _ in range(n))


def main():
    print(f"{beautiful_substrings('baeyh', 2)} {beautiful_substrings('abba', 1)} {beautiful_substrings('bcdf', 1)}")
    long = random_text(50000, 10)
    print(f"{beautiful_substrings(long, 1)} {beautiful_substrings(long, 4)} {beautiful_substrings(long, 1000)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 500
        kinds = 2 + next_random() % 9
        text = random_text(n, kinds)
        k = 1 + next_random() % [1, 10, 1000][next_random() % 3]
        found = beautiful_substrings(text, k)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"2000 random cases: {total} beautiful, checksum {check}")


main()
