// LeetCode #3025: Find the Number of Ways to Place People I -- the
// bench twin of place.kara: the points sorted by x rising and y
// falling, and walking on from each A, a point no higher than A counted
// when it stands above every such point already passed.
package main

import (
	"fmt"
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
		highest := int64(-1)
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
	const count, n, rounds = 20000, 50, int64(5)
	seed := int64(3025)
	cases := make([][][]int64, count)
	for c := range cases {
		seen := make([]bool, 51*51)
		points := make([][]int64, 0, n)
		for len(points) < n {
			x := nextRandom(&seed) % 51
			y := nextRandom(&seed) % 51
			if !seen[x*51+y] {
				seen[x*51+y] = true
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
