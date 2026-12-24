#!/usr/bin/env python3
# LeetCode #3481: Apply Substitutions -- Python
# mirror of the star arm: memoised depth-first
# expansion. The raw values go into a dict keyed by
# the single-letter key, and expanding a key scans
# its value once, splicing in the recursively
# expanded value of every %K% placeholder and copying
# literal chars through; the finished expansion is
# cached, so a key referenced many times is expanded
# only once. The text is then scanned the same way.


def apply_substitutions(replacements, text):
    raw = {key: value for key, value in replacements}
    cache = {}

    def expand_key(key):
        if key in cache:
            return cache[key]
        value = raw[key]
        out = []
        i = 0
        while i < len(value):
            if value[i] == "%":
                out.append(expand_key(value[i + 1]))
                i += 3
            else:
                out.append(value[i])
                i += 1
        cache[key] = "".join(out)
        return cache[key]

    out = []
    i = 0
    while i < len(text):
        if text[i] == "%":
            out.append(expand_key(text[i + 1]))
            i += 3
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def fold_result(check, s):
    check = fold_check(check, len(s))
    for b in s.encode():
        check = fold_check(check, b)
    return check


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


# one random DAG case from the LCG: n = 1 + r % 10
# keys 'A'.., each value 1..3 tokens -- with
# probability 1/3 a placeholder for a strictly
# higher-index key (so no cycle can form) when it
# still fits in 8 chars, else a run of 1..3 lowercase
# letters, truncated at 8 chars -- and the text every
# key's placeholder joined by '_' in a shuffled
# (Fisher-Yates) order. Draws happen in exactly this
# order in every mirror, discarded draws included.
def gen_case(seed):
    seed, r = next_random(seed)
    n = 1 + r % 10
    keys = "ABCDEFGHIJ"
    letters = "abcdefghijklmnopqrstuvwxyz"
    replacements = []
    for i in range(n):
        seed, r = next_random(seed)
        tokens = 1 + r % 3
        value = ""
        for _t in range(tokens):
            seed, r = next_random(seed)
            choice = r % 3
            if choice == 0 and i + 1 < n and len(value) + 3 <= 8:
                seed, r = next_random(seed)
                j = i + 1 + r % (n - i - 1)
                value += "%" + keys[j] + "%"
            else:
                seed, r = next_random(seed)
                run = 1 + r % 3
                for _k in range(run):
                    seed, r = next_random(seed)
                    c = letters[r % 26]
                    if len(value) < 8:
                        value += c
        replacements.append([keys[i], value])
    order = list(range(n))
    for i in range(n - 1, 0, -1):
        seed, r = next_random(seed)
        j = r % (i + 1)
        order[i], order[j] = order[j], order[i]
    text = "_".join("%" + keys[idx] + "%" for idx in order)
    return seed, replacements, text


# the big case: the doubling chain on all ten keys,
# A = "ab" and each later value "%prev%%prev%", with
# every key in the text, so the result is 2055 chars
# (segment lengths 2, 4, ..., 1024 plus 9 separators)
# while every value stays within 8 chars; sized so
# the brute arm's whole-text passes still finish.
def big_case():
    keys = "ABCDEFGHIJ"
    replacements = [["A", "ab"]]
    for i in range(1, 10):
        replacements.append(
            [keys[i], "%" + keys[i - 1] + "%%" + keys[i - 1] + "%"]
        )
    text = "_".join("%" + keys[i] + "%" for i in range(10))
    return replacements, text


def main():
    shown = [
        apply_substitutions([["A", "abc"], ["B", "def"]], "%A%_%B%"),
        apply_substitutions(
            [["A", "bce"], ["B", "ace"], ["C", "abc%B%"]],
            "%A%_%B%_%C%",
        ),
        apply_substitutions([["A", "x"]], "%A%"),
        apply_substitutions([["A", "abcdefgh"]], "%A%"),
        apply_substitutions(
            [["A", "%B%"], ["B", "%C%"], ["C", "z"]], "%A%_%B%_%C%"
        ),
        apply_substitutions(
            [["C", "z"], ["B", "%C%"], ["A", "%B%"]], "%A%_%B%_%C%"
        ),
        apply_substitutions(
            [["A", "%B%%C%"], ["B", "%D%d"], ["C", "e%D%"],
             ["D", "f"]],
            "%A%_%B%_%C%_%D%",
        ),
        apply_substitutions([["A", "%B%%B%"], ["B", "ab"]], "%A%_%B%"),
        apply_substitutions(
            [["A", "x%B%%C%"], ["B", "p"], ["C", "q"]], "%A%_%B%_%C%"
        ),
        apply_substitutions(
            [["A", "a"], ["B", "b"], ["C", "c"]], "%C%_%A%_%B%"
        ),
        apply_substitutions([["Z", "zo"], ["Q", "%Z%q"]], "%Q%_%Z%"),
        apply_substitutions(
            [["A", "%B%%C%xy"], ["B", "p"], ["C", "q"]],
            "%A%_%B%_%C%",
        ),
        apply_substitutions(
            [["A", "ab"], ["B", "%A%%A%"], ["C", "%B%%B%"]],
            "%A%_%B%_%C%",
        ),
        apply_substitutions([["A", "%B%x"], ["B", "yz"]], "%A%_%B%"),
        apply_substitutions([["A", "x%B%"], ["B", "yz"]], "%A%_%B%"),
        apply_substitutions([["A", "m%B%n"], ["B", "o"]], "%A%_%B%"),
        apply_substitutions(
            [["A", "%B%%C%"], ["B", "%D%"], ["C", "%D%"],
             ["D", "w"]],
            "%A%_%B%_%C%_%D%",
        ),
        apply_substitutions(
            [["A", "%B%"], ["B", "%C%"], ["C", "%D%"], ["D", "%E%"],
             ["E", "%F%"], ["F", "%G%"], ["G", "%H%"], ["H", "%I%"],
             ["I", "%J%"], ["J", "end"]],
            "%A%_%B%_%C%_%D%_%E%_%F%_%G%_%H%_%I%_%J%",
        ),
    ]
    print(" ".join(shown))
    big_replacements, big_text = big_case()
    big = apply_substitutions(big_replacements, big_text)
    print(f"big case: length {len(big)} checksum {fold_result(0, big)}")
    # 2000 random DAG cases from the LCG (seed 3481),
    # generated as gen_case describes.
    seed = 3481
    check = 0
    for _case in range(2000):
        seed, replacements, text = gen_case(seed)
        check = fold_result(
            check, apply_substitutions(replacements, text)
        )
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
