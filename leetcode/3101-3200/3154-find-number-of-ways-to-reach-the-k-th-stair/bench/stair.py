# LeetCode #3154 -- the ★ arm in Python: a path ends on k after j ups
# exactly when it took 2^j - k downs, C(j + 1, m) ways, read from a table
# of Pascal's triangle.


def ways_to_reach_stair(k):
    pascal = []
    for r in range(33):
        row = [1] * (r + 1)
        for c in range(1, r):
            row[c] = pascal[r - 1][c - 1] + pascal[r - 1][c]
        pascal.append(row)
    ways = 0
    for j in range(32):
        downs = (1 << j) - k
        if 0 <= downs <= j + 1:
            ways += pascal[j + 1][downs]
    return ways


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    seed = [3154]
    stairs = []
    for _ in range(20000):
        if next_random(seed) % 2 == 0:
            j = next_random(seed) % 30
            stairs.append((1 << j) - next_random(seed) % (j + 2))
        else:
            stairs.append((next_random(seed) * 32768 + next_random(seed)) % 1000000001)
    ways = 0
    check = 0
    for _ in range(6):
        for k in stairs:
            w = ways_to_reach_stair(k)
            ways += w
            check = (check * 31 + w) % 1000000007
    print(f"20000 stairs, 6 rounds: {ways} ways, checksum {check}")


main()
