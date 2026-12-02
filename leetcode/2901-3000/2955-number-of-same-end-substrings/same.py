# LeetCode #2955: Number of Same-End Substrings -- mirror of same.kara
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


def random_text(n, kinds):
    return "".join("abcdefghijklmnopqrstuvwxyz"[next_random() % kinds] for _ in range(n))


def random_queries(n, count):
    out = []
    for _ in range(count):
        a = next_random() % n
        b = next_random() % n
        out.append([min(a, b), max(a, b)])
    return out


def fold(answers, check):
    for x in answers:
        check = (check * 31 + x) % 1000000007
    return check


def fmt(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{fmt(same_end_substring_count('abcaab', [[0, 0], [1, 4], [2, 5], [0, 5]]))} {fmt(same_end_substring_count('abcd', [[0, 3]]))}")
    for kinds in [26, 2]:
        text = random_text(30000, kinds)
        queries = random_queries(30000, 1000)
        answers = same_end_substring_count(text, queries)
        print(f"{kinds} letters: sum {sum(answers)}, checksum {fold(answers, 0)}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 50
        kinds = [1, 3, 26][next_random() % 3]
        text = random_text(n, kinds)
        count = 1 + next_random() % 20
        queries = random_queries(n, count)
        answers = same_end_substring_count(text, queries)
        total += sum(answers)
        check = fold(answers, check)
    print(f"3000 random cases: {total} substrings, checksum {check}")


main()
