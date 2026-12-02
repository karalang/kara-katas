// LeetCode #3027: Find the Number of Ways to Place People II -- the
// bench twin of people.kara: the points sorted by x rising and y
// falling, and walking on from each A, a point no higher than A counted
// when it stands above every such point already passed.
package main

import (
	"fmt"
	"math"
	"sort"
)

func numberOfPairs(points [][]int64) int64 {
	sorted := make([][]int64, len(points))
	for i, p := range points {
		sorted[i] = append([]int64(nil), p...)
	}
	sort.Slice(sorted, func(i, j int) bool {
		if sorted[i][0] != sorted[j][0] {
			return sorted[i][0] < sorted[j][0]
		}
		return sorted[i][1] > sorted[j][1]
	})
	n := len(sorted)
	var pairs int64
	for i := 0; i < n; i++ {
		top := sorted[i][1]
		highest := int64(math.MinInt64)
		for j := i + 1; j < n; j++ {
			y := sorted[j][1]
			if y <= top && y > highest {
				pairs++
				highest = y
			}
		}
	}
	return pairs
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 20, 1000, int64(5)
	seed := int64(3027)
	cases := make([][][]int64, count)
	for c := range cases {
		seen := map[[2]int64]bool{}
		points := make([][]int64, 0, n)
		for len(points) < n {
			hi, lo := nextRandom(&seed), nextRandom(&seed)
			x := (hi<<15|lo)%2000000001 - 1000000000
			hi, lo = nextRandom(&seed), nextRandom(&seed)
			y := (hi<<15|lo)%2000000001 - 1000000000
			if !seen[[2]int64{x, y}] {
				seen[[2]int64{x, y}] = true
				points = append(points, []int64{x, y})
			}
		}
		cases[c] = points
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, points := range cases {
			check = (check*31 + numberOfPairs(points) + round) % 1000000007
		}
	}
	fmt.Printf("%d sets of %d points, %d rounds: checksum %d\n", count, n, rounds, check)
}
