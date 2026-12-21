# LeetCode #1485 bench -- Python: the star arm, same workload.
def clone_tree(val, left, right, random):
    n = len(val)
    mapping = {}
    cval = []
    stack = [0]
    while stack:
        node = stack.pop()
        mapping[node] = len(cval)
        cval.append(val[node])
        if right[node] >= 0: stack.append(right[node])
        if left[node] >= 0: stack.append(left[node])
    cleft = [-1]*n; cright = [-1]*n; crandom = [-1]*n
    for i in range(n):
        c = mapping[i]
        if left[i] >= 0: cleft[c] = mapping[left[i]]
        if right[i] >= 0: cright[c] = mapping[right[i]]
        if random[i] >= 0: crandom[c] = mapping[random[i]]
    inv = [-1]*n
    for i in range(n):
        inv[mapping[i]] = i
    out = []
    for i in range(n):
        c = mapping[i]
        out += [cval[c],
                inv[cleft[c]] if cleft[c] >= 0 else -1,
                inv[cright[c]] if cright[c] >= 0 else -1,
                inv[crandom[c]] if crandom[c] >= 0 else -1]
    return out

n = 100000
left = [2*i+1 if 2*i+1 < n else -1 for i in range(n)]
right = [2*i+2 if 2*i+2 < n else -1 for i in range(n)]
seed = 1485
check = 0
for _ in range(200):
    val = []
    for _ in range(n):
        seed = (seed * 1103515245 + 12345) % 2147483648
        val.append((seed // 65536) % 1000)
    random = []
    for _ in range(n):
        seed = (seed * 1103515245 + 12345) % 2147483648
        random.append((seed // 65536) % (n+1) - 1)
    for x in clone_tree(val, left, right, random):
        check = (check * 131 + x + 100) % 1000000007
print(f"200 rounds of 100000 nodes: checksum {check}")
