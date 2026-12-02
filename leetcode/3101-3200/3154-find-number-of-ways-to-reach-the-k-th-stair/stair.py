# LeetCode #3154 -- mirror of the ★ arm (a_stair.kara): a path ends on k
# after j ups exactly when it took 2^j - k downs, C(j + 1, m) ways, read
# from a table of Pascal's triangle.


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


def main():
    print(f"{ways_to_reach_stair(0)} {ways_to_reach_stair(1)}")
    total = 0
    check = 0
    for k in range(3001):
        w = ways_to_reach_stair(k)
        total += w
        check = (check * 31 + w) % 1000000007
    print(f"stairs 0 to 3000: {total} ways, checksum {check}")
    stairs = 0
    check = 0
    for j in range(30):
        for m in range(j + 2):
            k = (1 << j) - m
            if k >= 0:
                stairs += 1
                check = (check * 31 + ways_to_reach_stair(k)) % 1000000007
    print(f"{stairs} reachable stairs: checksum {check}; {ways_to_reach_stair(1000000000)} ways to 10^9")


main()
