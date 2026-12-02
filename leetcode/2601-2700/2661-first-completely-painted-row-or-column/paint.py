# LeetCode #2661: First Completely Painted Row or Column -- Python mirror
# of the ★ arm. Each number's row and column are looked up from where it
# sits in mat; painting it adds one to both counts, and the first index
# at which a row reaches n painted cells or a column m is the answer.


def first_complete_index(arr, mat):
    m, n = len(mat), len(mat[0])
    where = [(0, 0)] * (m * n + 1)
    for r in range(m):
        for c in range(n):
            where[mat[r][c]] = (r, c)
    rows = [0] * m
    cols = [0] * n
    for i, v in enumerate(arr):
        r, c = where[v]
        rows[r] += 1
        cols[c] += 1
        if rows[r] == n or cols[c] == m:
            return i
    return -1


seed = 2661


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def shuffled(k):
    p = list(range(1, k + 1))
    for i in range(k - 1, 0, -1):
        j = (next_random() * 32768 + next_random()) % (i + 1)
        p[i], p[j] = p[j], p[i]
    return p


def show(v):
    if v and isinstance(v[0], list):
        return "[" + ", ".join(show(r) for r in v) + "]"
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [([1, 3, 4, 2], [[1, 4], [2, 3]]),
             ([2, 8, 7, 4, 1, 3, 5, 6, 9], [[3, 2, 5], [1, 4, 6], [8, 7, 9]]),
             ([1], [[1]]), ([3, 1, 2], [[1, 2, 3]]), ([2, 3, 1], [[1], [2], [3]]),
             ([1, 4, 7, 2, 5, 3, 6, 8, 9], [[1, 2, 3], [4, 5, 6], [7, 8, 9]])]
    for arr, mat in fixed:
        print(f"{show(arr)} {show(mat)} -> {first_complete_index(arr, mat)}")
    for count, most in [(2000, 6), (3, 40)]:
        total = 0
        check = 0
        for _ in range(count):
            m = most if count == 3 else next_random() % most + 1
            n = most if count == 3 else next_random() % most + 1
            cells = shuffled(m * n)
            mat = [cells[r * n:(r + 1) * n] for r in range(m)]
            arr = shuffled(m * n)
            answer = first_complete_index(arr, mat)
            total += answer
            check = (check * 1009 + answer) % 1000000007
        print(f"{count} grids of up to {most} by {most}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
