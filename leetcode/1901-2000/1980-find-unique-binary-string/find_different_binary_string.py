# LeetCode #1980: Find Unique Binary String -- the ★ arm in Python


def find_different_binary_string(nums):
    # Cantor's diagonal: the answer's `i`-th bit is the opposite of the
    # `i`-th string's `i`-th bit, so it differs from every string in one
    # place at least
    return "".join("1" if nums[i][i] == "0" else "0" for i in range(len(nums)))


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def valid(nums, answer):
    return len(answer) == len(nums) and all(c in "01" for c in answer) and answer not in nums


def random_strings(n, low):
    seen = set()
    out = []
    while len(out) < n:
        s = ""
        for i in range(n):
            bit = 0 if low and i < n - 4 else next_random() % 2
            s += "1" if bit == 1 else "0"
        if s not in seen:
            seen.add(s)
            out.append(s)
    return out


def main():
    global seed
    examples = [["01", "10"], ["00", "01"], ["111", "011", "001"]]
    print("examples: " + " ".join("ok" if valid(e, find_different_binary_string(e)) else "WRONG" for e in examples))
    edges = [["0"], ["1"], ["00", "11"], ["000", "001", "010"], ["111", "110", "101"], ["1000", "0100", "0010", "0001"]]
    print("edges: " + " ".join("ok" if valid(e, find_different_binary_string(e)) else "WRONG" for e in edges))
    seed = 1980
    low = [f"{v:016b}" for v in range(16)]
    shifted = [f"{v:016b}" for v in range(1, 17)]
    random = random_strings(16, False)
    good = sum(1 for e in [low, shifted, random] if valid(e, find_different_binary_string(e)))
    print(f"the most: {good} of 3 valid")
    good = 0
    for c in range(3000):
        n = 1 + next_random() % 12
        nums = random_strings(n, c % 2 == 0 and n > 4)
        if valid(nums, find_different_binary_string(nums)):
            good += 1
    print(f"3000 random cases: {good} valid")


main()
