# LeetCode #3006: Find Beautiful Indices in the Given Array I -- the bench
# twin of beautiful.kara: every place where a starts and where b starts,
# found by comparing the slice there, then one pointer into b's places
# walked forward with the a places.


def starts(s, p):
    found = []
    if len(p) > len(s):
        return found
    for i in range(len(s) - len(p) + 1):
        if s[i:i + len(p)] == p:
            found.append(i)
    return found


def beautiful_indices(s, a, b, k):
    at_a = starts(s, a)
    at_b = starts(s, b)
    answer = []
    j = 0
    for i in at_a:
        while j < len(at_b) and at_b[j] < i - k:
            j += 1
        if j < len(at_b) and at_b[j] <= i + k:
            answer.append(i)
    return answer


seed = 3006


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, n, rounds = 20, 100000, 50
    cases = []
    for _ in range(count):
        letters = 2 + next_random() % 2
        s = "".join(chr(ord("a") + next_random() % letters) for _ in range(n))
        la = 1 + next_random() % 10
        at = next_random() % (n - la)
        a = s[at:at + la]
        lb = 1 + next_random() % 10
        bt = next_random() % (n - lb)
        b = s[bt:bt + lb]
        cases.append((s, a, b, 1 + next_random() % 1000))
    check = 0
    for rnd in range(rounds):
        for s, a, b, k in cases:
            found = beautiful_indices(s, a, b, k)
            last = found[-1] if found else -1
            check = (check * 31 + len(found) + last + rnd) % 1000000007
    print(f"{count} strings of {n} letters, {rounds} rounds: checksum {check}")


main()
