// LeetCode #3077 bench -- the ★ arm: one pass, for every j the best
// strength with the jth subarray ending at the current value and ending
// anywhere so far.
package main

import (
	"fmt"
	"math"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func maximumStrength(nums []int64, k int64) int64 {
	none := int64(math.MinInt64) / 2
	open := make([]int64, k+1)
	best := make([]int64, k+1)
	for j := range open {
		open[j] = none
		best[j] = none
	}
	best[0] = 0
	for _, x := range nums {
		for j := k; j >= 1; j-- {
			weight := j - k - 1
			if j%2 == 1 {
				weight = k - j + 1
			}
			open[j] = max(open[j], best[j-1]) + weight*x
			best[j] = max(best[j], open[j])
		}
	}
	return best[k]
}

func main() {
	count, size, k, rounds := 10, 10000, int64(99), 2
	seed := int64(3077)
	cases := make([][]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, size)
		for i := range cases[c] {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			magnitude := (hi*32768 + lo) % 1000000001
			if nextRandom(&seed)%2 == 0 {
				cases[c][i] = magnitude
			} else {
				cases[c][i] = -magnitude
			}
		}
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + maximumStrength(nums, k)%1000000007 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d values with k = %d, %d rounds: checksum %d\n", count, size, k, rounds, check)
}
