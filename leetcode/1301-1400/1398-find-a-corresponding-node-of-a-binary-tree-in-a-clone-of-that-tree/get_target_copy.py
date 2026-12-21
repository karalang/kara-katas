# LeetCode #1398: Find a Corresponding Node of a Binary Tree in a
# Clone of That Tree -- Python mirror of the ★ arm: parallel DFS of
# original and clone (trees as left/right child arrays, clone ids
# permuted).


def get_target_copy(left, right, cleft, cright, croot, target):
    stack = [(0, croot)]
    while stack:
        node, clone = stack.pop()
        if node == target:
            return clone
        if left[node] >= 0:
            stack.append((left[node], cleft[clone]))
        if right[node] >= 0:
            stack.append((right[node], cright[clone]))
    return -1


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def drawn(n):
    left = [-1] * n
    right = [-1] * n
    for i in range(1, n):
        parent = (i - 1) // 2
        if i % 2 == 1:
            left[parent] = i
        else:
            right[parent] = i
    perm = list(range(n))
    i = n - 1
    while i > 0:
        j = next_random() % (i + 1)
        perm[i], perm[j] = perm[j], perm[i]
        i -= 1
    cleft = [-1] * n
    cright = [-1] * n
    for node in range(n):
        if left[node] >= 0:
            cleft[perm[node]] = perm[left[node]]
        if right[node] >= 0:
            cright[perm[node]] = perm[right[node]]
    return left, right, cleft, cright, perm[0]


print(
    get_target_copy([-1, -1, -1], [1, 2, -1], [-1, -1, -1], [2, -1, 1], 0, 2),
    get_target_copy([-1, -1], [-1, -1], [-1, -1], [-1, -1], 1, 0),
)
seed = 42
left, right, cleft, cright, croot = drawn(100000)
print(f"100000 nodes: {get_target_copy(left, right, cleft, cright, croot, 100000 - 1)}")
seed = 1398
check = 0
for _case in range(2000):
    n = next_random() % 30 + 1
    left, right, cleft, cright, croot = drawn(n)
    target = next_random() % n
    check = (check * 131 + get_target_copy(left, right, cleft, cright, croot, target)) % 1000000007
print(f"2000 random cases: checksum {check}")
