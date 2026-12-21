# LeetCode #1469 bench -- Python: the star arm, same workload.
def lonely_nodes(val, left, right):
    out = []
    stack = [0]
    while stack:
        node = stack.pop()
        l, r = left[node], right[node]
        if (l >= 0) != (r >= 0):
            out.append(val[l if l >= 0 else r])
        if l >= 0: stack.append(l)
        if r >= 0: stack.append(r)
    return sorted(out)

n = 100000
left = [2*i+1 if 2*i+1 < n else -1 for i in range(n)]
right = [2*i+2 if 2*i+2 < n else -1 for i in range(n)]
seed = 1469
check = 0
for _ in range(200):
    val = []
    for _ in range(n):
        seed = (seed * 1103515245 + 12345) % 2147483648
        val.append((seed // 65536) % 1000)
    got = lonely_nodes(val, left, right)
    check = (check * 131 + len(got) * 100000 + sum(got)) % 1000000007
print(f"200 rounds of 100000 nodes: checksum {check}")
