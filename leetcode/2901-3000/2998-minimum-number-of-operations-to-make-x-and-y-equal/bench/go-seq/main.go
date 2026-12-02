// LeetCode #2998: Minimum Number of Operations to Make X and Y Equal --
// the bench twin of steps.kara: above y, the walk down against the four
// ways to a multiple of 5 or 11 and a division, memoized in a map.
package main

import "fmt"

func fewest(x, y int64, memo map[int64]int64) int64 {
	if x <= y {
		return y - x
	}
	if known, ok := memo[x]; ok {
		return known
	}
	best := x - y
	for _, d := range []int64{5, 11} {
		down := x % d
		best = min(best, down+1+fewest(x/d, y, memo))
		best = min(best, d-down+1+fewest(x/d+1, y, memo))
	}
	memo[x] = best
	return best
}

func minimumOperationsToMakeEqual(x, y int64) int64 {
	return fewest(x, y, map[int64]int64{})
}

var seed int64 = 2998

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 1000000, int64(20)
	xs := make([]int64, count)
	ys := make([]int64, count)
	for i := 0; i < count; i++ {
		xs[i] = 1 + nextRandom()%10000
		ys[i] = 1 + nextRandom()%10000
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for i := 0; i < count; i++ {
			check = (check*31 + minimumOperationsToMakeEqual(xs[i], ys[i]) + round) % 1000000007
		}
	}
	fmt.Printf("%d pairs up to 10000, %d rounds: checksum %d\n", count, rounds, check)
}
