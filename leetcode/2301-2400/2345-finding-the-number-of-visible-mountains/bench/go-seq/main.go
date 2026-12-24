// LeetCode #2345 bench -- Go: the star arm (base intervals
// sorted by left edge ascending, right edge descending, a stack
// of furthest-reaching right edges deciding visibility) on 100
// cases of 5000 peaks from the LCG, x and y in 1..20000.
package main

import (
	"fmt"
	"sort"
)

type interval struct {
	left     int64
	negRight int64
}

func visibleMountains(peaks [][]int64) int64 {
	intervals := make([]interval, 0, len(peaks))
	for _, p := range peaks {
		intervals = append(intervals, interval{p[0] - p[1], -(p[0] + p[1])})
	}
	sort.Slice(intervals, func(i, j int) bool {
		if intervals[i].left != intervals[j].left {
			return intervals[i].left < intervals[j].left
		}
		return intervals[i].negRight < intervals[j].negRight
	})
	var stack []int64
	var count int64
	for i, iv := range intervals {
		right := -iv.negRight
		duplicate := (i+1 < len(intervals) && intervals[i+1] == iv) ||
			(i > 0 && intervals[i-1] == iv)
		if len(stack) == 0 || right > stack[len(stack)-1] {
			stack = append(stack, right)
			if !duplicate {
				count++
			}
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2345
	var check int64
	for c := 0; c < 100; c++ {
		var peaks [][]int64
		for i := 0; i < 5000; i++ {
			x := 1 + nextRandom(&seed)%20000
			y := 1 + nextRandom(&seed)%20000
			peaks = append(peaks, []int64{x, y})
		}
		got := visibleMountains(peaks)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 cases of 5000 peaks: checksum %d\n", check)
}
