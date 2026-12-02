"""LeetCode #2606: Find the Substring With Maximum Cost -- the ★ arm in
Python, benched: the same table and walk, and the same workload as
cost.kara."""


def maximum_cost_substring(s, chars, vals):
    value = list(range(1, 27))
    for i, c in enumerate(chars):
        value[ord(c) - 97] = vals[i]
    best = 0
    here = 0
    for c in s:
        here = max(here + value[ord(c) - 97], 0)
        best = max(best, here)
    return best


def main():
    seed = 2606

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    s = "".join(chr(97 + next_random() % 26) for _ in range(100000))
    check = 0
    for p in range(2000):
        chars = []
        vals = []
        for i in range(26):
            if next_random() % 4 == 0:
                chars.append(chr(97 + i))
                vals.append(next_random() % 2001 - 1000)
        check = (check * 31 + maximum_cost_substring(s, "".join(chars), vals) + p) % 1000000007
    print(f"2000 passes over 100000 letters: checksum {check}")


if __name__ == "__main__":
    main()
