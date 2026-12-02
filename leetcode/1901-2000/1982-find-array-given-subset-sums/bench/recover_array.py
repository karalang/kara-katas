# LeetCode #1982 bench: ten arrays of 15 values from -666 to 666, each
# array's 32768 subset sums shuffled, drawn once; then 300 calls of the ★
# arm, each on the sums the checksum so far picks, the values it finds
# folded into the checksum in the order found.


def recover_array(n, sums):
    # the two smallest sums differ by the smallest magnitude `d` among the
    # values; the sums split into those without that value and those with
    # it, paired off from the smallest up by two pointers over the sorted
    # list. The value is `d` when the half without it still holds a zero,
    # and `-d` otherwise, and the search goes on in the half that does
    cur = sorted(sums)
    answer = []
    for _ in range(n):
        d = cur[1] - cur[0]
        used = [False] * len(cur)
        without = []
        with_ = []
        j = 0
        for i in range(len(cur)):
            if used[i]:
                continue
            used[i] = True
            if j <= i:
                j = i + 1
            while used[j] or cur[j] != cur[i] + d:
                j += 1
            used[j] = True
            without.append(cur[i])
            with_.append(cur[j])
        if 0 in without:
            answer.append(d)
            cur = without
        else:
            answer.append(-d)
            cur = with_
    return answer


seed = 1982


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


n = 15
sets = []
for _ in range(10):
    sums = [0]
    for _ in range(n):
        v = next_random() % 1333 - 666
        sums += [s + v for s in sums]
    i = len(sums) - 1
    while i > 0:
        j = next_random() % (i + 1)
        sums[i], sums[j] = sums[j], sums[i]
        i -= 1
    sets.append(sums)
check = 0
for _ in range(300):
    k = check % 10
    for v in recover_array(n, sets[k]):
        check = (check * 31 + v + 667) % 1000000007
print(f"300 calls: checksum {check}")
