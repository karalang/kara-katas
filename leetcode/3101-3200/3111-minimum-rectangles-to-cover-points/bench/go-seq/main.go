// LeetCode #3111 bench -- the ★ arm: x sorted, the leftmost point not
// yet covered starts a rectangle reaching x + w.
package main

import (
	"fmt"
	"sort"
)

func minRectanglesToCoverPoints(points [][2]int64, w int64) int64 {
	xs := make([]int64, len(points))
	for i, p := range points {
		xs[i] = p[0]
	}
	sort.Slice(xs, func(a, b int) bool { return xs[a] < xs[b] })
	count, reach := int64(0), int64(-1)
	for _, x := range xs {
		if x > reach {
			count++
			reach = x + w
		}
	}
	return count
}

var seed int64 = 3111

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n := 12, 200000
	cases := make([][][2]int64, 0, count)
	for c := 0; c < count; c++ {
		points := make([][2]int64, n)
		for j := range points {
			high := nextRandom()
			low := nextRandom()
			points[j] = [2]int64{(high*32768 + low) % 1000000001, nextRandom()}
		}
		cases = append(cases, points)
	}
	check := int64(0)
	for r, points := range cases {
		// w = 0, every distinct x its own rectangle, and w = 5000 (r + 1)
		for _, w := range []int64{0, 5000 * int64(r+1)} {
			check = (check*31 + minRectanglesToCoverPoints(points, w)) % 1000000007
		}
	}
	fmt.Printf("%d sets of %d points, 2 widths each: checksum %d\n", count, n, check)
}
