// LeetCode #2943: Maximize Area of Square Hole in Grid -- Go mirror of
// hole.kara (★): each bar list copied and sorted, the longest run found in
// one scan, the side the shorter run plus one.
package main

import (
	"fmt"
	"slices"
)

func longestGap(bars []int64) int64 {
	sorted := slices.Clone(bars)
	slices.Sort(sorted)
	best, run := int64(1), int64(1)
	for i := 1; i < len(sorted); i++ {
		if sorted[i] == sorted[i-1]+1 {
			run++
		} else {
			run = 1
		}
		best = max(best, run)
	}
	return best + 1
}

func maximizeSquareHoleArea(n, m int64, hBars, vBars []int64) int64 {
	side := min(longestGap(hBars), longestGap(vBars))
	return side * side
}

var seed int64 = 2943

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomBars() []int64 {
	bars := make([]int64, 0, 100)
	x := int64(2)
	for len(bars) < 100 {
		bars = append(bars, x)
		x += 1 + nextRandom()%2
	}
	for i := len(bars) - 1; i >= 1; i-- {
		j := nextRandom() % int64(i+1)
		bars[i], bars[j] = bars[j], bars[i]
	}
	return bars
}

func main() {
	const count, rounds, n = 20000, 20, 1000000000
	type grid struct{ h, v []int64 }
	cases := make([]grid, 0, count)
	for c := 0; c < count; c++ {
		h := randomBars()
		v := randomBars()
		cases = append(cases, grid{h, v})
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, g := range cases {
			check = (check*31 + maximizeSquareHoleArea(n, n, g.h, g.v) + round) % 1000000007
		}
	}
	fmt.Printf("%d grids of 100 bars each way, %d rounds: checksum %d\n", count, rounds, check)
}
