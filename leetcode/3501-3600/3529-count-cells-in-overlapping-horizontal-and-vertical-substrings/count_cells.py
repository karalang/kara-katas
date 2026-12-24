#!/usr/bin/env python3
# LeetCode #3529: Count Cells in
# Overlapping Horizontal and Vertical
# Substrings -- Python mirror of the
# star arm: KMP on both flattenings,
# difference-array marking. Reading the
# grid row by row (wrapping to the next
# row, never back to the top) gives one
# text; reading it column by column
# (wrapping to the next column) gives
# another. A cell counts when it lies
# in at least one occurrence of the
# pattern in each text. KMP finds every
# occurrence in each text in linear
# time, and each occurrence marks its
# span with two difference-array updates
# (+1 at its start, -1 just past its
# end) instead of touching every
# covered cell; one prefix sum per text
# then says which reading positions are
# covered. A vertical reading position
# pos is the cell (pos % rows,
# pos / rows), so the final scan maps
# it back to its row-major index and
# counts the cells covered in both
# directions. The grid is a list of row
# strings. The out-of-constraint empty
# grid, empty pattern, or pattern
# longer than the grid answers 0.


def kmp_prefix(pattern):
    pi = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = pi[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        pi[i] = j
    return pi


def kmp_marked(text, pattern, pi):
    total = len(text)
    plen = len(pattern)
    diff = [0] * (total + 1)
    j = 0
    for i in range(total):
        while j > 0 and text[i] != pattern[j]:
            j = pi[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == plen:
            diff[i + 1 - plen] += 1
            diff[i + 1] -= 1
            j = pi[j - 1]
    marked = [False] * total
    cover = 0
    for i in range(total):
        cover += diff[i]
        marked[i] = cover > 0
    return marked


def count_cells(grid, pattern):
    rows = len(grid)
    if rows == 0:
        return 0
    cols = len(grid[0])
    total = rows * cols
    plen = len(pattern)
    if cols == 0 or plen == 0 or plen > total:
        return 0
    pi = kmp_prefix(pattern)
    horiz_text = "".join(grid)
    horiz = kmp_marked(horiz_text, pattern, pi)
    vert_text = "".join(
        grid[r][c]
        for c in range(cols)
        for r in range(rows))
    vert = kmp_marked(vert_text, pattern, pi)
    answer = 0
    for pos in range(total):
        cell = (pos % rows) * cols + pos // rows
        if horiz[cell] and vert[pos]:
            answer += 1
    return answer


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, r = next_random(seed)
    rows = 1 + r % 6
    seed, r = next_random(seed)
    cols = 1 + r % 6
    grid = []
    for _row in range(rows):
        chars = []
        for _col in range(cols):
            seed, r = next_random(seed)
            chars.append(chr(97 + r % 3))
        grid.append("".join(chars))
    seed, r = next_random(seed)
    plen = 1 + r % 4
    if plen > rows * cols:
        plen = rows * cols
    chars = []
    for _i in range(plen):
        seed, r = next_random(seed)
        chars.append(chr(97 + r % 3))
    return seed, grid, "".join(chars)


def big_case():
    seed = 1234567
    grid = []
    for _row in range(40):
        chars = []
        for _col in range(50):
            seed, r = next_random(seed)
            chars.append(chr(97 + r % 2))
        grid.append("".join(chars))
    chars = []
    for _i in range(6):
        seed, r = next_random(seed)
        chars.append(chr(97 + r % 2))
    return grid, "".join(chars)


def fold(check, answer):
    return (check * 131 + answer) % 1000000007


def main():
    cases = [
        (["aacc", "bbbc", "aaba", "caac",
          "aaba"], "abaca"),
        (["caaa", "aaba", "bbaa", "aaba"],
         "aba"),
        (["a"], "a"),
        (["ab", "cd"], "abcd"),
        (["ab", "cd"], "acbd"),
        (["aa", "aa"], "aa"),
        (["ababa"], "aba"),
        (["a", "b", "a"], "aba"),
        (["ab", "cd"], "e"),
        (["a"], "aa"),
        (["ab", "ca"], "bca"),
        (["ab", "ca"], "acb"),
        (["aaa", "aaa"], "aa"),
        (["ab", "ab"], "ab"),
        (["ba", "ab"], "ab"),
        (["abc", "bca", "cab"], "abc"),
    ]
    shown = [str(count_cells(grid, pattern))
             for grid, pattern in cases]
    print(" ".join(shown))
    big_grid, big_pattern = big_case()
    print(f"big case: checksum "
          f"{fold(0, count_cells(big_grid, big_pattern))}")
    # 1000 random cases from the LCG (seed
    # 3529), generated as in random_case,
    # each answer folded in by fold.
    seed = 3529
    check = 0
    for _case in range(1000):
        seed, grid, pattern = random_case(seed)
        check = fold(
            check, count_cells(grid, pattern))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
