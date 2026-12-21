// LeetCode #1453 bench -- Go: pair-defined centers, same workload.
package main

import (
	"fmt"
	"math"
)

func countInside(points [][2]int, cx, cy, r float64) int64 {
	var count int64
	for _, p := range points {
		dx := float64(p[0]) - cx
		dy := float64(p[1]) - cy
		if dx*dx+dy*dy <= r*r+1e-9 {
			count++
		}
	}
	return count
}

func numPoints(points [][2]int, r int) int64 {
	rf := float64(r)
	var best int64
	for i, pi := range points {
		if single := countInside(points, float64(pi[0]), float64(pi[1]), rf); single > best {
			best = single
		}
		for j, pj := range points {
			if i == j {
				continue
			}
			dx := float64(pj[0] - pi[0])
			dy := float64(pj[1] - pi[1])
			dist := math.Sqrt(dx*dx + dy*dy)
			if dist > 2*rf || dist == 0 {
				continue
			}
			h := math.Sqrt(rf*rf - dist*dist/4)
			mx := float64(pi[0]+pj[0]) / 2
			my := float64(pi[1]+pj[1]) / 2
			ox := -dy / dist * h
			oy := dx / dist * h
			if c := countInside(points, mx+ox, my+oy, rf); c > best {
				best = c
			}
			if c := countInside(points, mx-ox, my-oy, rf); c > best {
				best = c
			}
		}
	}
	return best
}

func main() {
	seed := int64(1453)
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	check := int64(0)
	for round := 0; round < 100; round++ {
		points := make([][2]int, 60)
		for i := range points {
			points[i] = [2]int{int(next() % 51), int(next() % 51)}
		}
		check = (check*131 + numPoints(points, 10)) % 1000000007
	}
	fmt.Printf("100 rounds of 60 points: checksum %d\n", check)
}
