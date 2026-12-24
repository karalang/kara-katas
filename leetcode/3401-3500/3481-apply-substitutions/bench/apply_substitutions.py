#!/usr/bin/env python3
# LeetCode #3481 bench -- Python: the star arm
# (memoised depth-first expansion through a cache
# dict) on 5000 copies of the doubling chain: ten
# keys A..J with A = "ab" and each later value
# "%prev%%prev%", text every key's placeholder joined
# by '_', so each result is 2055 chars (segment
# lengths 2, 4, ..., 1024 plus 9 separators). The
# replacements and text are rebuilt inside the timed
# region for every case; the checksum folds in each
# result's length and then each byte.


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


def build_case():
    keys = "ABCDEFGHIJ"
    replacements = [["A", "ab"]]
    for i in range(1, 10):
        replacements.append(
            [keys[i], "%" + keys[i - 1] + "%%" + keys[i - 1] + "%"]
        )
    text = "_".join("%" + keys[i] + "%" for i in range(10))
    return replacements, text


def main():
    check = 0
    for _case in range(5000):
        replacements, text = build_case()
        got = apply_substitutions(replacements, text)
        check = (check * 131 + len(got)) % 1000000007
        for b in got.encode():
            check = (check * 131 + b) % 1000000007
    print(f"5000 cases: checksum {check}")


if __name__ == "__main__":
    main()
