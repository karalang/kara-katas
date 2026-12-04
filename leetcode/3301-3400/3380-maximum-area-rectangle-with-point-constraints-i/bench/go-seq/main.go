// LeetCode #3380 -- the bench in Go, the ★ arm: a rectangle is fixed by its
// lower-left and upper-right corners; for each such pair of points, the
// other two corners must be points too, found in a map used as a set, and
// no other point may lie inside the rectangle or on its edges. The
// largest area kept.
package main

import "fmt"

func maxRectangleArea(points [][]int64) int64 {
	at := map[[2]int64]struct{}{}
	for _, p := range points {
		at[[2]int64{p[0], p[1]}] = struct{}{}
	}
	best := int64(-1)
	for _, a := range points {
		for _, b := range points {
			x1, y1, x2, y2 := a[0], a[1], b[0], b[1]
			if x1 >= x2 || y1 >= y2 {
				continue
			}
			_, ok1 := at[[2]int64{x1, y2}]
			_, ok2 := at[[2]int64{x2, y1}]
			if !ok1 || !ok2 {
				continue
			}
			within := 0
			for _, p := range points {
				if p[0] >= x1 && p[0] <= x2 && p[1] >= y1 && p[1] <= y2 {
					within++
				}
			}
			if within == 4 {
				area := (x2 - x1) * (y2 - y1)
				if area > best {
					best = area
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

// a point from 0 to top in each coordinate, not yet among the points
func fresh(seed *int64, points [][]int64, top int64) []int64 {
	for {
		p := []int64{nextRandom(seed) % (top + 1), nextRandom(seed) % (top + 1)}
		taken := false
		for _, q := range points {
			if q[0] == p[0] && q[1] == p[1] {
				taken = true
			}
		}
		if !taken {
			return p
		}
	}
}

func main() {
	// 10 points, the constraints' most, on a grid from 0 to 4 so that
	// rectangles are common, drawn once; then 300000 rounds, the r-th moving
	// one point to a place no point holds and answering again
	seed := int64(3380)
	points := [][]int64{}
	for len(points) < 10 {
		points = append(points, fresh(&seed, points, 4))
	}
	var total, check int64
	for r := 0; r < 300000; r++ {
		points[r%10] = fresh(&seed, points, 4)
		got := maxRectangleArea(points)
		total += got
		check = (check*31 + got + 1) % 1000000007
	}
	fmt.Printf("300000 rounds over 10 points: sum %d, checksum %d\n", total, check)
}
