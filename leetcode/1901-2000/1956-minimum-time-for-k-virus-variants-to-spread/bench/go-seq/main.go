// LeetCode #1956 bench -- Go: the star arm (bounding-box cells, k-th
// smallest distance by sorting a reused buffer) on 20 rounds of 50
// points with coordinates in 1..100 from the LCG, k drawn from 1..50
// after each round's points.
package main

import (
	"fmt"
	"slices"
)

func abs(v int64) int64 {
	if v < 0 {
		return -v
	}
	return v
}

func minDaysKVariants(points [][2]int64, k int64) int64 {
	n := len(points)
	minX := points[0][0]
	maxX := points[0][0]
	minY := points[0][1]
	maxY := points[0][1]
	for i := 1; i < n; i++ {
		if points[i][0] < minX {
			minX = points[i][0]
		}
		if points[i][0] > maxX {
			maxX = points[i][0]
		}
		if points[i][1] < minY {
			minY = points[i][1]
		}
		if points[i][1] > maxY {
			maxY = points[i][1]
		}
	}
	dist := make([]int64, n)
	var best int64 = 1000000
	for x := minX; x <= maxX; x++ {
		for y := minY; y <= maxY; y++ {
			for i := 0; i < n; i++ {
				dist[i] = abs(x-points[i][0]) + abs(y-points[i][1])
			}
			slices.Sort(dist)
			if dist[k-1] < best {
				best = dist[k-1]
			}
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 1956
	var check int64
	for round := 0; round < 20; round++ {
		var points [][2]int64
		for i := 0; i < 50; i++ {
			x := 1 + nextRandom(&seed)%100
			y := 1 + nextRandom(&seed)%100
			points = append(points, [2]int64{x, y})
		}
		k := 1 + nextRandom(&seed)%50
		got := minDaysKVariants(points, k)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 rounds of 50 points: checksum %d\n", check)
}
