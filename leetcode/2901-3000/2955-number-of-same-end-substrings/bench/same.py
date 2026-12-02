# LeetCode #2955: Number of Same-End Substrings -- Python mirror of same.kara
# (★): prefix counts of every letter, and c * (c + 1) / 2 same-end
# substrings for a letter seen c times in the range.


def same_end_substring_count(s, queries):
    n = len(s)
    before = [[0] * 26]
    for p in range(n):
        row = before[p][:]
        row[ord(s[p]) - 97] += 1
        before.append(row)
    answers = []
    for q in queries:
        count = 0
        for c in range(26):
            seen = before[q[1] + 1][c] - before[q[0]][c]
            count += seen * (seen + 1) // 2
        answers.append(count)
    return answers


seed = 2955


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds, n = 10, 2, 30000
    cases = []
    for _ in range(count):
        text = "".join("abcdefghijklmnopqrstuvwxyz"[next_random() % 26] for _ in range(n))
        queries = []
        for _ in range(n):
            a = next_random() % n
            b = next_random() % n
            queries.append([min(a, b), max(a, b)])
        cases.append((text, queries))
    check = 0
    for rnd in range(rounds):
        for text, queries in cases:
            for x in same_end_substring_count(text, queries):
                check = (check * 31 + x + rnd) % 1000000007
    print(f"{count} texts of {n} letters and queries, {rounds} rounds: checksum {check}")


main()
