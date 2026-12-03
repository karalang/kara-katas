// LeetCode #3288 -- the bench, in Go, the same as path.kara: the points
// below and left of point k and those above and right of it, each
// reduced to its longest increasing subsequence by patience sorting on y
// after a sort by x with ties by y falling; the answer is the two plus
// one.
package main

import (
	"fmt"
	"sort"
)

type point struct{ x, y int64 }

func longestChain(points []point) int64 {
	sort.Slice(points, func(a, b int) bool {
		if points[a].x != points[b].x {
			return points[a].x < points[b].x
		}
		return points[a].y > points[b].y
	})
	tails := []int64{}
	for _, p := range points {
		place := sort.Search(len(tails), func(i int) bool { return tails[i] >= p.y })
		if place == len(tails) {
			tails = append(tails, p.y)
		} else {
			tails[place] = p.y
		}
	}
	return int64(len(tails))
}

func maxPathLength(coordinates [][]int64, k int) int64 {
	kx, ky := coordinates[k][0], coordinates[k][1]
	before := []point{}
	after := []point{}
	for _, c := range coordinates {
		x, y := c[0], c[1]
		if x < kx && y < ky {
			before = append(before, point{x, y})
		} else if x > kx && y > ky {
			after = append(after, point{x, y})
		}
	}
	return longestChain(before) + 1 + longestChain(after)
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

type set struct {
	points [][]int64
	ks     []int
}

func main() {
	// 10 sets of 100000 points, the constraints' most: x distinct by
	// construction and out of order, y up to 10^9, each asked for 8 k
	// drawn among them, all drawn before any is answered
	seed = 3288
	sets := []set{}
	for s := 0; s < 10; s++ {
		points := [][]int64{}
		for i := int64(0); i < 100000; i++ {
			x := (i*7919)%100000*10000 + nextRandom()%10000
			y := (nextRandom()*32768 + nextRandom()) % 1000000000
			points = append(points, []int64{x, y})
		}
		ks := []int{}
		for j := 0; j < 8; j++ {
			ks = append(ks, int(nextRandom()%100000))
		}
		sets = append(sets, set{points, ks})
	}
	var total, check int64
	for _, s := range sets {
		for _, k := range s.ks {
			length := maxPathLength(s.points, k)
			total += length
			check = (check*31 + length) % 1000000007
		}
	}
	fmt.Printf("10 sets of 100000 points, 8 k each: length sum %d, checksum %d\n", total, check)
}
