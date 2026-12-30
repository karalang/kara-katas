// Bench for LeetCode #3710: the star arm
// on 60 cases of 90 points, coordinates in
// -1000..999 from the LCG seeded 3710,
// continuing across cases; generation is
// inside the timed region. Sink folds each
// answer with (check*131+ans)%1000000007.
// Untested: no Go toolchain here.
package main

import (
	"fmt"
	"sort"
)

func dist(points [][2]int64, i, j int) int64 {
	dx := points[i][0] - points[j][0]
	if dx < 0 {
		dx = -dx
	}
	dy := points[i][1] - points[j][1]
	if dy < 0 {
		dy = -dy
	}
	return dx + dy
}

func bipartite(points [][2]int64, d int64) bool {
	n := len(points)
	color := make([]int64, n)
	for i := range color {
		color[i] = -1
	}
	for s := 0; s < n; s++ {
		if color[s] >= 0 {
			continue
		}
		color[s] = 0
		stack := []int{s}
		for len(stack) > 0 {
			u := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			for v := 0; v < n; v++ {
				if v != u && dist(points, u, v) < d {
					if color[v] == color[u] {
						return false
					}
					if color[v] < 0 {
						color[v] = 1 - color[u]
						stack = append(stack, v)
					}
				}
			}
		}
	}
	return true
}

func maxPartitionFactor(points [][2]int64) int64 {
	if len(points) < 3 {
		return 0
	}
	n := len(points)
	distances := []int64{}
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			distances = append(distances, dist(points, i, j))
		}
	}
	sort.Slice(distances, func(a, b int) bool {
		return distances[a] < distances[b]
	})
	var lo, hi, best int64 = 0, int64(len(distances)) - 1, 0
	for lo <= hi {
		mid := (lo + hi) / 2
		if bipartite(points, distances[mid]) {
			best = distances[mid]
			lo = mid + 1
		} else {
			hi = mid - 1
		}
	}
	return best
}

func main() {
	var seed int64 = 3710
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 60; c++ {
		points := make([][2]int64, 0, 90)
		for t := 0; t < 90; t++ {
			x := next()%2000 - 1000
			y := next()%2000 - 1000
			points = append(points, [2]int64{x, y})
		}
		check = (check*131 + maxPartitionFactor(points)) % 1000000007
	}
	fmt.Printf("60 cases: checksum %d\n", check)
}
