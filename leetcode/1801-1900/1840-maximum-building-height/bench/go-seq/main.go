// LeetCode #1840: Maximum Building Height -- the bench in Go: the ★ arm over
// 100 calls on the first 50000 to 99999 of one list of 10^5 restrictions on
// 10^9 buildings, built once out of order, with limits up to 10^9, each
// run's length drawn from the checksum so far. Each call copies its run, a
// list of two-number lists, as the arm takes its list by value.
package main

import (
	"fmt"
	"slices"
)

func maxBuilding(n int64, restrictions [][]int64) int64 {
	limits := make([][2]int64, 0, len(restrictions)+1)
	for _, r := range restrictions {
		limits = append(limits, [2]int64{r[0], r[1]})
	}
	limits = append(limits, [2]int64{1, 0})
	slices.SortFunc(limits, func(a, b [2]int64) int {
		if a[0] != b[0] {
			if a[0] < b[0] {
				return -1
			}
			return 1
		}
		if a[1] < b[1] {
			return -1
		}
		if a[1] > b[1] {
			return 1
		}
		return 0
	})
	m := len(limits)
	for i := 1; i < m; i++ {
		limits[i][1] = min(limits[i][1], limits[i-1][1]+limits[i][0]-limits[i-1][0])
	}
	for i := m - 2; i >= 0; i-- {
		limits[i][1] = min(limits[i][1], limits[i+1][1]+limits[i+1][0]-limits[i][0])
	}
	var best int64
	for i := 1; i < m; i++ {
		low, high := limits[i-1][1], limits[i][1]
		gap := limits[i][0] - limits[i-1][0]
		diff := low - high
		if diff < 0 {
			diff = -diff
		}
		best = max(best, max(low, high)+(gap-diff)/2)
	}
	return max(best, limits[m-1][1]+n-limits[m-1][0])
}

func main() {
	seed := int64(1840)
	nextRandom := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	base := make([][]int64, 0, 100000)
	for k := int64(0); k < 100000; k++ {
		slot := k * 7919 % 100000
		id := 2 + slot*9999 + nextRandom()%9999
		hi := nextRandom()
		base = append(base, []int64{id, (hi*32768 + nextRandom()) % 1000000001})
	}
	var check int64
	for call := int64(0); call < 100; call++ {
		n := 50000 + (check+call)%50000
		run := make([][]int64, n)
		for k := range run {
			run[k] = []int64{base[k][0], base[k][1]}
		}
		check = (check*31 + maxBuilding(1000000000, run)) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
