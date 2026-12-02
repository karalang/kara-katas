# LeetCode #2953: Count Complete Substrings -- mirror of complete.kara
# (★): the word cut into runs of near neighbours, then a window of m * k
# letters slid along each run for every m, with a tally of the letters
# at exactly k.


def count_complete_substrings(word, k):
    s = word.encode()
    n = len(s)
    total = 0
    start = 0
    while start < n:
        end = start + 1
        while end < n and abs(s[end] - s[end - 1]) <= 2:
            end += 1
        for m in range(1, 27):
            size = m * k
            if size > end - start:
                break
            counts = [0] * 26
            exact = 0
            for p in range(start, end):
                c = s[p] - 97
                counts[c] += 1
                if counts[c] == k:
                    exact += 1
                elif counts[c] == k + 1:
                    exact -= 1
                if p - start >= size:
                    d = s[p - size] - 97
                    if counts[d] == k:
                        exact -= 1
                    elif counts[d] == k + 1:
                        exact += 1
                    counts[d] -= 1
                if p - start + 1 >= size and exact == m:
                    total += 1
        start = end
    return total


seed = 2953


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_text(n, kinds):
    return "".join("abcdefghijklmnopqrstuvwxyz"[next_random() % kinds] for _ in range(n))


def main():
    print(f"{count_complete_substrings('igigee', 2)} {count_complete_substrings('aaabbbccc', 3)}")
    long = random_text(10000, 3)
    same = "a" * 10000
    print(f"{count_complete_substrings(long, 2)} {count_complete_substrings(same, 100)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 60
        kinds = [3, 6, 26][next_random() % 3]
        text = random_text(n, kinds)
        k = 1 + next_random() % [1, 3, 5][next_random() % 3]
        found = count_complete_substrings(text, k)
        total += found
        check = (check * 31 + found) % 1000000007
    print(f"20000 random cases: {total} complete, checksum {check}")


main()
