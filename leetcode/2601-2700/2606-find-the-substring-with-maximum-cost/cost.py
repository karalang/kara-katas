"""LeetCode #2606: Find the Substring With Maximum Cost -- the Python
mirror of the ★ arm: a table of the 26 letter values, then Kadane's
walk, a substring below nothing dropped for the empty one."""


def maximum_cost_substring(s, chars, vals):
    value = list(range(1, 27))
    for i, c in enumerate(chars):
        value[ord(c) - ord("a")] = vals[i]
    best = 0
    here = 0
    for c in s:
        here = max(here + value[ord(c) - ord("a")], 0)
        best = max(best, here)
    return best


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_word(length, letters, seed):
    return "".join(chr(ord("a") + next_random(seed) % letters) for _ in range(length))


def random_values(seed):
    chars = []
    vals = []
    for i in range(26):
        if next_random(seed) % 4 == 0:
            at = next_random(seed) % (len(vals) + 1)
            chars.insert(at, chr(ord("a") + i))
            vals.insert(at, next_random(seed) % 2001 - 1000)
    return "".join(chars), vals


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        ("adaa", "d", [-1000]),
        ("abc", "abc", [-1, -1, -1]),
        ("z", "", []),
        ("aaa", "a", [-5]),
        ("abcab", "b", [-10]),
        ("zz", "z", [1000]),
    ]
    for s, chars, vals in fixed:
        print(f"{s}, {chars}, {show(vals)} -> {maximum_cost_substring(s, chars, vals)}")
    seed = [2606]
    for count, longest, letters in [(2000, 12, 5), (5, 3000, 26)]:
        total = 0
        check = 0
        for _ in range(count):
            length = longest if count == 5 else next_random(seed) % longest + 1
            s = random_word(length, letters, seed)
            chars, vals = random_values(seed)
            answer = maximum_cost_substring(s, chars, vals)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} strings of up to {longest} letters from {letters}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
