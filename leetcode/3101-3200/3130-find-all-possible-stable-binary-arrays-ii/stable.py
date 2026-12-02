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


seed = 3130


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{number_of_stable_arrays(1, 1, 2)} {number_of_stable_arrays(1, 2, 1)} {number_of_stable_arrays(3, 3, 2)}")
    print(f"{number_of_stable_arrays(1000, 1000, 1)} {number_of_stable_arrays(1000, 1000, 37)} {number_of_stable_arrays(1000, 1000, 1000)}")
    check = 0
    for _ in range(400):
        zero = 1 + next_random() % 30
        one = 1 + next_random() % 30
        limit = 1 + next_random() % 30
        check = (check * 31 + number_of_stable_arrays(zero, one, limit)) % 1000000007
    print(f"400 random cases: checksum {check}")


main()
