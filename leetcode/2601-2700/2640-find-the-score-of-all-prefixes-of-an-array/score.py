"""LeetCode #2640: Find the Score of All Prefixes of an Array -- the Python
mirror of the ★ arm: one walk keeping the largest number so far and the
score so far."""


def find_prefix_score(nums):
    answer = []
    largest = 0
    score = 0
    for x in nums:
        largest = max(largest, x)
        score += x + largest
        answer.append(score)
    return answer


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        [2, 3, 7, 5, 10],
        [1, 1, 2, 4, 8, 16],
        [5],
        [3, 2, 1],
        [1, 2, 3],
        [1000000000, 1000000000],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {show(find_prefix_score(nums))}")
    seed = [2640]
    for count, most, top in [(2000, 10, 100), (3, 1000, 1000000000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random(seed) % most + 1
            nums = []
            for _ in range(n):
                hi = next_random(seed)
                nums.append((hi * 32768 + next_random(seed)) % top + 1)
            for s in find_prefix_score(nums):
                total += s
                check = (check * 31 + s) % 1000000007
        print(f"{count} arrays of up to {most} numbers to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
