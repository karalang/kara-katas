# LeetCode #3015: Count the Number of Houses at a Certain Distance I --
# the bench twin of houses.kara: every pair i < j, the shortest way along
# the street or across the extra street either way, counted twice.


def count_of_pairs(n, x, y):
    result = [0] * n
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            along = j - i
            across = abs(x - i) + 1 + abs(y - j)
            back = abs(y - i) + 1 + abs(x - j)
            d = min(along, across, back)
            result[d - 1] += 2
    return result


def main():
    count, n, rounds = 2000, 100, 5
    seed = 3015
    streets = []
    for _ in range(count):
        seed = (seed * 1103515245 + 12345) % 2147483648
        x = 1 + (seed // 65536) % n
        seed = (seed * 1103515245 + 12345) % 2147483648
        y = 1 + (seed // 65536) % n
        streets.append((x, y))
    check = 0
    for rnd in range(rounds):
        for x, y in streets:
            for c in count_of_pairs(n, x, y):
                check = (check * 31 + c + rnd) % 1000000007
    print(f"{count} streets of {n} houses, {rounds} rounds: checksum {check}")


main()
