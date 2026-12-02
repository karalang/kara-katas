# LeetCode #1981 bench: ten 30 x 30 matrices of values from 1 to 70, each
# with a target from 1 to 800, drawn once; then 300 calls of the ★ arm,
# each on the matrix the checksum so far picks.


def minimize_the_difference(mat, target):
    # the sums reachable with one value from each row so far, as a list of
    # flags up to the largest possible sum, 70 rows of 70; each row's
    # flags made from the last row's, every reachable sum plus every value
    most = 70 * 70
    reach = [False] * (most + 1)
    reach[0] = True
    for row in mat:
        nxt = [False] * (most + 1)
        for s in range(most + 1):
            if reach[s]:
                for v in row:
                    if s + v <= most:
                        nxt[s + v] = True
        reach = nxt
    best = 1 << 63
    for s in range(most + 1):
        if reach[s]:
            best = min(best, abs(s - target))
    return best


seed = 1981


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


mats = []
targets = []
for _ in range(10):
    mats.append([[1 + next_random() % 70 for _ in range(30)] for _ in range(30)])
    targets.append(1 + next_random() % 800)
check = 0
for _ in range(300):
    k = check % 10
    check = (check * 31 + minimize_the_difference(mats[k], targets[k]) + 1) % 1000000007
print(f"300 calls: checksum {check}")
