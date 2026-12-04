// LeetCode #3301 -- the bench, in Go, the same as towers.kara: the limits
// sorted from the top, each tower taking its own limit or one less than
// the tower before it, whichever is lower, and -1 once a tower has no
// height left.
package main

import (
	"fmt"
	"math"
	"slices"
)

func maximumTotalSum(maximumHeight []int64) int64 {
	heights := slices.Clone(maximumHeight)
	slices.Sort(heights)
	slices.Reverse(heights)
	var total int64
	var limit int64 = math.MaxInt64
	for _, h := range heights {
		limit = min(limit-1, h)
		if limit <= 0 {
			return -1
		}
		total += limit
	}
	return total
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 60 arrays of 100000 limits, the constraints' most, from 1 to 10^9,
	// all drawn before any is answered
	seed = 3301
	cases := make([][]int64, 0, 60)
	for c := 0; c < 60; c++ {
		heights := make([]int64, 100000)
		for i := range heights {
			high := nextRandom()
			heights[i] = 1 + (high*32768+nextRandom())%1000000000
		}
		cases = append(cases, heights)
	}
	var total, check int64
	for _, heights := range cases {
		best := maximumTotalSum(heights)
		total += best
		check = (check*31 + best + 1) % 1000000007
	}
	fmt.Printf("60 arrays of 100000 towers: best sum %d, checksum %d\n", total, check)
}
