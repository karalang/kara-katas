// LeetCode #2911: Minimum Changes to Make K Semi-palindromes -- the
// bench's Go mirror (see ../semi.kara).
package main

import "fmt"

const none = 1000000000

var seed int64 = 2911

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minimumChanges(b []byte, k int) int64 {
	n := len(b)
	cost := make([][]int64, n+1)
	for i := range cost {
		cost[i] = make([]int64, n+1)
		for j := range cost[i] {
			cost[i][j] = none
		}
	}
	for i := 0; i < n; i++ {
		for j := i + 2; j <= n; j++ {
			length := j - i
			for d := 1; d < length; d++ {
				if length%d != 0 {
					continue
				}
				var changes int64
				for r := 0; r < d; r++ {
					for lo, hi := i+r, j-d+r; lo < hi; lo, hi = lo+d, hi-d {
						if b[lo] != b[hi] {
							changes++
						}
					}
				}
				cost[i][j] = min(cost[i][j], changes)
			}
		}
	}
	best := make([][]int64, n+1)
	for j := range best {
		best[j] = make([]int64, k+1)
		for p := range best[j] {
			best[j][p] = none
		}
	}
	best[0][0] = 0
	for j := 2; j <= n; j++ {
		for p := 1; p <= k; p++ {
			for i := 2 * (p - 1); i < j-1; i++ {
				if best[i][p-1] < none {
					best[j][p] = min(best[j][p], best[i][p-1]+cost[i][j])
				}
			}
		}
	}
	return best[n][k]
}

func main() {
	const count, rounds, n = 30, 2, 200
	type kase struct {
		s []byte
		k int
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		letters := 1 + nextRandom()%26
		s := make([]byte, n)
		for i := range s {
			s[i] = byte(97 + nextRandom()%letters)
		}
		k := 1 + nextRandom()%(n/2)
		cases = append(cases, kase{s, int(k)})
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, c := range cases {
			changes := minimumChanges(c.s, c.k)
			total += changes
			check = (check*31 + changes + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d, %d rounds: changes total %d, checksum %d\n", count, n, rounds, total, check)
}
