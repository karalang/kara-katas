# LeetCode #2549: Count Distinct Numbers on Board -- Python mirror of the
# ★ arm (board.kara): the board ends as 2 to n, except a lone 1.


def distinct_integers(n):
    return 1 if n == 1 else n - 1


for n in [5, 3, 1, 2, 4, 100]:
    print(f"n = {n} -> {distinct_integers(n)}")
total = 0
check = 0
for n in range(1, 101):
    answer = distinct_integers(n)
    total += answer
    check = (check * 31 + answer) % 1000000007
print(f"n from 1 to 100: total {total}, checksum {check}")
