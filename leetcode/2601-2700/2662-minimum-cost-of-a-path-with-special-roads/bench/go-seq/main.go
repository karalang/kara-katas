// LeetCode #2662: Minimum Cost of a Path With Special Roads -- the ★ arm
// in Go, benched: Dijkstra over the road ends, the nearest unsettled one
// picked by a scan, the same workload as roads.kara.
package main

import "fmt"

func iabs(v int64) int64 {
	if v < 0 {
		return -v
	}
	return v
}

func walk(ax, ay, bx, by int64) int64 {
	return iabs(ax-bx) + iabs(ay-by)
}

func minimumCost(start, target []int64, roads [][]int64) int64 {
	k := len(roads)
	dist := make([]int64, k)
	for i, r := range roads {
		dist[i] = walk(start[0], start[1], r[0], r[1]) + r[4]
	}
	settled := make([]bool, k)
	best := walk(start[0], start[1], target[0], target[1])
	for step := 0; step < k; step++ {
		u := -1
		for i := 0; i < k; i++ {
			if !settled[i] && (u == -1 || dist[i] < dist[u]) {
				u = i
			}
		}
		settled[u] = true
		ux, uy := roads[u][2], roads[u][3]
		if home := dist[u] + walk(ux, uy, target[0], target[1]); home < best {
			best = home
		}
		for j := 0; j < k; j++ {
			if !settled[j] {
				through := dist[u] + walk(ux, uy, roads[j][0], roads[j][1]) + roads[j][4]
				if through < dist[j] {
					dist[j] = through
				}
			}
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func between(seed *int64, lo, hi int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return lo + (a*32768+b)%(hi-lo+1)
}

func draw(seed *int64, span int64) []int64 {
	r := make([]int64, 5)
	for q := range r {
		r[q] = between(seed, 1, span)
	}
	return r
}

func main() {
	span, k := int64(100000), int64(1000)
	seed := int64(2662)
	roads := make([][]int64, k)
	for i := range roads {
		roads[i] = draw(&seed, span)
	}
	start := []int64{1, 1}
	target := []int64{span, span}
	check := int64(0)
	for pass := int64(0); pass < 100; pass++ {
		for q := 0; q < 20; q++ {
			i := between(&seed, 0, k-1)
			roads[i] = draw(&seed, span)
		}
		answer := minimumCost(start, target, roads)
		check = (check*1009 + answer + pass) % 1000000007
	}
	fmt.Printf("100 passes over 1000 roads: checksum %d\n", check)
}
