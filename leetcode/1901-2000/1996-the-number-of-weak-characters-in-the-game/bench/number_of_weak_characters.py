# LeetCode #1996: The Number of Weak Characters in the Game -- bench, the
# ★ arm in Python


def number_of_weak_characters(properties):
    srt = sorted(properties, key=lambda p: (-p[0], p[1]))
    most = 0
    weak = 0
    for p in srt:
        if p[1] < most:
            weak += 1
        most = max(most, p[1])
    return weak


seed = 1996


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    lists = []
    for _ in range(10):
        props = []
        for _ in range(100000):
            a = 1 + next_random() % 100000
            d = 1 + next_random() % 100000
            props.append([a, d])
        lists.append(props)
    check = 0
    for _ in range(40):
        check = (check * 31 + number_of_weak_characters(lists[check % 10])) % 1000000007
    print(f"40 calls: checksum {check}")


main()
