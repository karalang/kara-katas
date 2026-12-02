# LeetCode #1948 bench: ten random trees of 5000 folders named from three
# letters drawn once as path lists, then 100 calls of the ★ arm, each on
# the list the checksum so far picks; the folders left and their names
# counted into the checksum.


def delete_duplicate_folder(paths):
    # the trie in one list, index 0 the root, each folder's subfolders by name
    children = [{}]
    for path in paths:
        at = 0
        for name in path:
            if name not in children[at]:
                children.append({})
                children[at][name] = len(children) - 1
            at = children[at][name]
    # each folder's signature, its subfolders' names and signatures in name
    # order, bottom up, as a subfolder always comes after its parent
    n = len(children)
    sig = [""] * n
    for u in range(n - 1, -1, -1):
        sig[u] = "".join(f"{name}({sig[v]})" for name, v in sorted(children[u].items()))
    seen = {}
    for u in range(1, n):
        if sig[u]:
            seen[sig[u]] = seen.get(sig[u], 0) + 1
    out = []
    stack = [(0, [])]
    while stack:
        u, path = stack.pop()
        for name, v in sorted(children[u].items()):
            if not sig[v] or seen.get(sig[v], 0) < 2:
                longer = path + [name]
                out.append(longer)
                stack.append((v, longer))
    return out


seed = 1948


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def random_paths(size, letters):
    paths = [[]]
    taken = [0]
    while len(paths) < size + 1:
        parent = next_random() % len(paths)
        start = next_random() % letters
        for k in range(letters):
            letter = (start + k) % letters
            if taken[parent] & (1 << letter) == 0:
                taken[parent] |= 1 << letter
                paths.append(paths[parent] + [chr(ord("a") + letter)])
                taken.append(0)
                break
    return paths[1:]


def main():
    sets = [random_paths(5000, 3) for _ in range(10)]
    check = 0
    for _ in range(100):
        left = delete_duplicate_folder(sets[check % 10])
        names = sum(len(p) for p in left)
        check = (check * 31 + len(left) * 7 + names) % 1000000007
    print(f"100 calls: checksum {check}")


main()
