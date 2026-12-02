# LeetCode #3149 -- the ★ arm's mirror: a table over (the set placed,
# the last placed), filled from the full set down, holds the least cost
# of finishing the cycle back to 0; the answer is read off from 0, each
# time taking the smallest next value that keeps the least.


def find_permutation(nums):
    n = len(nums)
    full = (1 << n) - 1
    none = 1 << 62
    finish = [none] * ((1 << n) * n)
    for last in range(n):
        finish[full * n + last] = abs(last - nums[0])
    for mask in range(full - 1, 0, -1):
        if mask & 1 == 0:
            continue
        for last in range(n):
            if (mask >> last) & 1 == 0:
                continue
            least = none
            for nxt in range(n):
                if (mask >> nxt) & 1 == 0:
                    least = min(least, abs(last - nums[nxt]) + finish[(mask | (1 << nxt)) * n + nxt])
            finish[mask * n + last] = least
    perm = [0]
    mask = 1
    last = 0
    while mask != full:
        for nxt in range(n):
            if (mask >> nxt) & 1 == 0 and abs(last - nums[nxt]) + finish[(mask | (1 << nxt)) * n + nxt] == finish[mask * n + last]:
                perm.append(nxt)
                mask |= 1 << nxt
                last = nxt
                break
    return perm


seed = 3149


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def shuffled(n):
    out = list(range(n))
    i = n
    while i > 1:
        j = next_random() % i
        i -= 1
        out[i], out[j] = out[j], out[i]
    return out


def fold(check, values):
    for v in values:
        check = (check * 31 + v) % 1000000007
    return check


def main():
    print(f"{find_permutation([1, 0, 2])} {find_permutation([0, 2, 1])}")
    wide = 0
    for _ in range(3):
        wide = fold(wide, find_permutation(shuffled(14)))
    reversed_values = list(range(13, -1, -1))
    print(f"14 values: checksum {wide}, reversed {find_permutation(reversed_values)}")
    check = 0
    for _ in range(1000):
        n = 2 + next_random() % 8
        check = fold(check, find_permutation(shuffled(n)))
    print(f"1000 random permutations: checksum {check}")


main()
