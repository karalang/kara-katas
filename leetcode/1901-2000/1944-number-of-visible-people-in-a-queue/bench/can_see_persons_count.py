# LeetCode #1944: Number of Visible People in a Queue -- the bench in Python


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


seed = 1944


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


queues = []
for _ in range(10):
    h = list(range(1, 100001))
    for i in range(len(h) - 1, 0, -1):
        a = next_random()
        b = next_random()
        j = (a * 32768 + b) % (i + 1)
        h[i], h[j] = h[j], h[i]
    queues.append(h)
check = 0
for _ in range(200):
    for s in can_see_persons_count(queues[check % 10]):
        check = (check * 31 + s + 1) % 1000000007
print(f"200 calls: checksum {check}")
