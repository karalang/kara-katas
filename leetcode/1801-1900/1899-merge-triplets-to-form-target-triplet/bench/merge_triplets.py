# LeetCode #1899: Merge Triplets to Form Target Triplet --
# the bench in Python: the ★ arm over 500 calls on 20 lists of 10^5 random
# triplets, built once, each call's list drawn from the checksum so far.


def merge_triplets(triplets, target):
    met = [False] * 3
    for t in triplets:
        if t[0] <= target[0] and t[1] <= target[1] and t[2] <= target[2]:
            for i in range(3):
                if t[i] == target[i]:
                    met[i] = True
    return met[0] and met[1] and met[2]


seed = 1899


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    cases = []
    targets = []
    for c in range(20):
        # 10^5 triplets of 1 to 1000; the target the merge of every
        # thousandth, or for every second list one place of it raised by one
        ts = [[1 + next_random() % 1000 for _ in range(3)] for _ in range(100000)]
        target = [0, 0, 0]
        for k in range(100):
            for i in range(3):
                target[i] = max(target[i], ts[k * 1000][i])
        if c % 2 == 1:
            target[c % 3] += 1
        cases.append(ts)
        targets.append(target)
    check = 0
    for call in range(500):
        c = (check * 7 + call) % 20
        check = (check * 31 + (2 if merge_triplets(cases[c], targets[c]) else 1)) % 1000000007
    print(f"500 calls: checksum {check}")


main()
