# LeetCode #3074 -- the ★ arm's mirror: only the total of the apples
# matters, and the fewest boxes are the largest ones, taken in order.


def minimum_boxes(apple, capacity):
    left = sum(apple)
    boxes = sorted(capacity, reverse=True)
    used = 0
    for c in boxes:
        if left <= 0:
            break
        left -= c
        used += 1
    return used


def main():
    seed = 3074

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    print(f"{minimum_boxes([1, 3, 2], [4, 3, 1, 5, 2])} {minimum_boxes([5, 5, 5], [2, 4, 2, 7])}")
    full = [50] * 50
    stairs = list(range(1, 51))
    print(f"{minimum_boxes(full, full)} {minimum_boxes(stairs, full)}")
    total = 0
    check = 0
    for _ in range(20000):
        top = [3, 10, 50][nr() % 3]
        n = 1 + nr() % 50
        m = 1 + nr() % 50
        apple = [1 + nr() % top for _ in range(n)]
        capacity = [1 + nr() % top for _ in range(m)]
        short = sum(apple) - sum(capacity)
        if short > 0:
            capacity.append(short)
        boxes = minimum_boxes(apple, capacity)
        total += boxes
        check = (check * 31 + boxes) % 1000000007
    print(f"20000 random cases: {total} boxes, checksum {check}")


main()
