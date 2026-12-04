# LeetCode #1470: Shuffle the Array -- Python mirror of shuffle.kara


def shuffle(nums, n):
    out = []
    for i in range(n):
        out.append(nums[i])
        out.append(nums[i + n])
    return out


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n, top):
    return [1 + next_random() % top for _ in range(2 * n)]


def show(v):
    return "[" + ",".join(str(x) for x in v) + "]"


def main():
    global seed
    print(show(shuffle([2, 5, 1, 3, 4, 7], 3)))
    print(show(shuffle([1, 2, 3, 4, 4, 3, 2, 1], 4)))
    print(show(shuffle([1, 1, 2, 2], 2)))
    print(show(shuffle([7, 9], 1)))
    print(show(shuffle([1000] * 6, 3)))
    got = shuffle(list(range(1, 1001)), 500)
    print(f"1000 counting up: {got[0]} {got[1]} {got[2]} {got[3]} .. {got[998]} {got[999]}")
    seed = 1470
    check = 0
    length = 0
    for _ in range(3000):
        n = 1 + next_random() % 500
        top = 1 + next_random() % 1000
        got = shuffle(draw(n, top), n)
        length += len(got)
        for x in got:
            check = (check * 31 + x) % 1000000007
    print(f"3000 random arrays: {length} values, checksum {check}")


main()
