# LeetCode #1944: Number of Visible People in a Queue -- the ★ arm in Python


def can_see_persons_count(heights):
    # the queue walked from the right with a stack of the people still in
    # view: each person sees everyone shorter they pop, then the first
    # taller one left
    n = len(heights)
    seen = [0] * n
    stack = []
    for i in range(n - 1, -1, -1):
        while stack and stack[-1] <= heights[i]:
            stack.pop()
            seen[i] += 1
        if stack:
            seen[i] += 1
        stack.append(heights[i])
    return seen


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n, top):
    h = list(range(1, top + 1))
    for i in range(len(h) - 1, 0, -1):
        a = next_random()
        b = next_random()
        j = (a * 32768 + b) % (i + 1)
        h[i], h[j] = h[j], h[i]
    return h[:n]


def fold(seen):
    check = 0
    for s in seen:
        check = (check * 31 + s + 1) % 1000000007
    return check


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    global seed
    print(show(can_see_persons_count([10, 6, 8, 5, 11, 9])), show(can_see_persons_count([5, 1, 2, 3, 10])))
    print(" ".join(show(can_see_persons_count(h)) for h in [[1], [2, 1], [1, 2, 3], [3, 2, 1], [5, 1, 4]]))
    seed = 1944
    mixed = can_see_persons_count(draw(100000, 100000))
    rising = can_see_persons_count(list(range(1, 100001)))
    falling = can_see_persons_count(list(range(100000, 0, -1)))
    print(f"the most: {fold(mixed)} {fold(rising)} {fold(falling)}")
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 8
        check = (check * 31 + fold(can_see_persons_count(draw(n, 20)))) % 1000000007
    print(f"3000 random cases: checksum {check}")


main()
