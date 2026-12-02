# LeetCode #1975 bench: ten 250 x 250 matrices of values from -10^5 to
# 10^5 drawn once; then 400 calls of the ★ arm, each on the matrix the
# checksum so far picks.


def max_matrix_sum(matrix):
    # a flip of two neighbours moves a minus sign anywhere, two at a time,
    # so every minus can be cleared but one when their count is odd; that
    # one is left on the smallest magnitude
    total = 0
    negatives = 0
    smallest = 1 << 63
    for row in matrix:
        for x in row:
            total += abs(x)
            if x < 0:
                negatives += 1
            smallest = min(smallest, abs(x))
    return total if negatives % 2 == 0 else total - 2 * smallest


seed = 1975


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


matrices = []
for _ in range(10):
    m = []
    for _ in range(250):
        row = []
        for _ in range(250):
            a = next_random()
            b = next_random()
            row.append((a * 32768 + b) % 200001 - 100000)
        m.append(row)
    matrices.append(m)
check = 0
for _ in range(400):
    check = (check * 31 + max_matrix_sum(matrices[check % 10])) % 1000000007
print(f"400 calls: checksum {check}")
