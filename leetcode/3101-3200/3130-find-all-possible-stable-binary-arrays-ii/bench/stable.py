# LeetCode #3130 -- the ★ arm's mirror: ends[i][j][b] counts the stable
# arrays of i zeros and j ones ending in bit b; a bit put after any array
# is stable unless it makes a run of limit + 1, and those arrays are
# taken away.


def number_of_stable_arrays(zero, one, limit):
    m = 1000000007
    ends = [[[0, 0] for _ in range(one + 1)] for _ in range(zero + 1)]
    for i in range(1, min(zero, limit) + 1):
        ends[i][0][0] = 1
    for j in range(1, min(one, limit) + 1):
        ends[0][j][1] = 1
    for i in range(1, zero + 1):
        for j in range(1, one + 1):
            zero_end = ends[i - 1][j][0] + ends[i - 1][j][1]
            if i > limit:
                zero_end -= ends[i - limit - 1][j][1]
            one_end = ends[i][j - 1][0] + ends[i][j - 1][1]
            if j > limit:
                one_end -= ends[i][j - limit - 1][0]
            ends[i][j][0] = zero_end % m
            ends[i][j][1] = one_end % m
    return (ends[zero][one][0] + ends[zero][one][1]) % m


def main():
    check = 0
    for k in range(8):
        limit = 1 + 125 * k
        check = (check * 31 + number_of_stable_arrays(1000, 1000, limit)) % 1000000007
    print(f"1000 zeros and 1000 ones at 8 limits: checksum {check}")


main()
