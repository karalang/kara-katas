# LeetCode #2661: First Completely Painted Row or Column -- the ★ arm in
# Python, benched: each number's row and column looked up from where it
# sits, a count per row and per column, the same workload as paint.kara.


def first_complete_index(arr, mat):
    m = len(mat)
    n = len(mat[0])
    where_at = [(0, 0)] * (m * n + 1)
    for r in range(m):
        for c in range(n):
            where_at[mat[r][c]] = (r, c)
    rows = [0] * m
    cols = [0] * n
    for i in range(len(arr)):
        r, c = where_at[arr[i]]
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


def place(n):
    a = next_random()
    b = next_random()
    return (a * 32768 + b) % n


def shuffled(k):
    p = list(range(1, k + 1))
    for i in range(k - 1, 0, -1):
        j = place(i + 1)
        p[i], p[j] = p[j], p[i]
    return p


def main():
    side = 500
    cells = side * side
    flat = shuffled(cells)
    mat = [flat[r * side:(r + 1) * side] for r in range(side)]
    arr = shuffled(cells)
    check = 0
    for pass_ in range(80):
        for _ in range(1000):
            i = place(cells)
            j = place(cells)
            arr[i], arr[j] = arr[j], arr[i]
        answer = first_complete_index(arr, mat)
        check = (check * 1009 + answer + pass_) % 1000000007
    print(f"80 passes over a 500 by 500 grid: checksum {check}")


main()
