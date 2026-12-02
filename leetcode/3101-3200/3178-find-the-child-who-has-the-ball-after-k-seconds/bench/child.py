# Mirror of child.kara's bench (the ★ arm).


def number_of_child(n, k):
    r = k % (2 * (n - 1))
    return r if r < n else 2 * (n - 1) - r


def main():
    total = 0
    check = 0
    for r in range(9000):
        for n in range(2, 51):
            for j in range(50):
                child = number_of_child(n, 1 + (j + r) % 50)
                total += child
                check = (check * 31 + child + 1) % 1000000007
    print(f"2450 pairs, 9000 rounds: index sum {total}, checksum {check}")


main()
