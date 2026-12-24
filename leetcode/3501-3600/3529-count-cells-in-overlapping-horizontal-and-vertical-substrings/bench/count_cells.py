#!/usr/bin/env python3
# LeetCode #3529 bench -- Python: the
# star arm (KMP on both flattenings,
# difference-array marking) on 40 grids
# of 200 x 500 cells over the letters
# a..b drawn by the LCG (seed 3529; an
# 8-letter pattern over a..b is drawn
# first). Generation is inside the
# timed region. The checksum folds in
# each grid's answer as
# check = (check * 131 + answer) %
# 1000000007.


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


def main():
    seed = 3529
    chars = []
    for _i in range(8):
        seed, r = next_random(seed)
        chars.append(chr(97 + r % 2))
    pattern = "".join(chars)
    check = 0
    for _grid in range(40):
        grid = []
        for _row in range(200):
            chars = []
            for _col in range(500):
                seed, r = next_random(seed)
                chars.append(chr(97 + r % 2))
            grid.append("".join(chars))
        check = (check * 131
                 + count_cells(grid, pattern)) \
            % 1000000007
    print(f"40 grids: checksum {check}")


if __name__ == "__main__":
    main()
