// LeetCode #3464 bench -- Go: the star arm (perimeter
// coordinates, binary search on d, greedy circular jumps
// on the doubled array) on 50 random cases of 15000
// boundary points on a side-1000000000 square at k = 25,
// points drawn as perimeter coordinates from the LCG
// (three draws combined per coordinate). The checksum
// folds in each answer.
package main

import (
	"fmt"
	"sort"
)

func lowerBound(vals []int64, target, lo, hi int64) int64 {
	for lo < hi {
		mid := (lo + hi) / 2
		if vals[mid] < target {
			lo = mid + 1
		} else {
			hi = mid
		}
	}
	return lo
}

func feasible(coords, doubled []int64, side, k, d int64) bool {
	if d <= 0 {
		return true
	}
	n := int64(len(coords))
	var start int64
	for start == 0 || (start < n && coords[start]-coords[0] < d) {
		cur := start
		ok := true
		for jump := int64(0); jump < k-1; jump++ {
			cur = lowerBound(doubled, doubled[cur]+d, cur+1, start+n)
			if cur >= start+n {
				ok = false
				break
			}
		}
		if ok && doubled[cur]+d <= doubled[start]+4*side {
			return true
		}
		start++
	}
	return false
}

func maxDistance(side int64, points [][]int64, k int64) int64 {
	coords := make([]int64, 0, len(points))
	for _, pt := range points {
		x, y := pt[0], pt[1]
		switch {
		case y == 0:
			coords = append(coords, x)
		case x == side:
			coords = append(coords, side+y)
		case y == side:
			coords = append(coords, 3*side-x)
		default:
			coords = append(coords, 4*side-y)
		}
	}
	sort.Slice(coords, func(a, b int) bool { return coords[a] < coords[b] })
	n := int64(len(coords))
	doubled := make([]int64, 0, 2*n)
	for i := int64(0); i < 2*n; i++ {
		offset := int64(0)
		if i >= n {
			offset = 4 * side
		}
		doubled = append(doubled, coords[i%n]+offset)
	}
	var lo int64
	hi := 4 * side / k
	if hi > side {
		hi = side
	}
	hi++
	for hi-lo > 1 {
		mid := (lo + hi) / 2
		if feasible(coords, doubled, side, k, mid) {
			lo = mid
		} else {
			hi = mid
		}
	}
	return lo
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func pointAt(side, p int64) []int64 {
	switch {
	case p < side:
		return []int64{p, 0}
	case p < 2*side:
		return []int64{side, p - side}
	case p < 3*side:
		return []int64{3*side - p, side}
	default:
		return []int64{0, 4*side - p}
	}
}

func main() {
	var seed int64 = 3464
	var check int64
	for c := 0; c < 50; c++ {
		points := make([][]int64, 0, 15000)
		for i := 0; i < 15000; i++ {
			a := nextRandom(&seed)
			b := nextRandom(&seed)
			d := nextRandom(&seed)
			p := ((a*32768+b)*32768 + d) % 4000000000
			points = append(points, pointAt(1000000000, p))
		}
		check = (check*131 + maxDistance(1000000000, points, 25)) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
