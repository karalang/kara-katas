// Bench for LeetCode #3588: the star arm on 20
// cases of n = 100000 (the constraint
// ceiling), generated in the loop: for case c
// and index i, idx = (i * 7919 + c * 104729) %
// 1000000 and the point is (idx % 1000 + 1,
// idx / 1000 + 1) -- 7919 is coprime to
// 1000000, so the points in a case are unique,
// spread over a 1000-by-1000 grid with about
// 100 points sharing each x and each y, which
// is what makes the grouping maps and the
// span-times-height scoring do real work.
// Generation is inside the timed region for
// every implementation. The sink folds every
// answer as check = (check * 131 + (got + 1) %
// 1000000007) % 1000000007 and prints "20
// cases: checksum N".

package main

import "fmt"

func maxTriangleArea(coords [][]int64) int64 {
	if len(coords) < 3 {
		return -1
	}
	byX := make(map[int64][2]int64)
	byY := make(map[int64][2]int64)
	minX, maxX := coords[0][0], coords[0][0]
	minY, maxY := coords[0][1], coords[0][1]
	for _, p := range coords {
		x, y := p[0], p[1]
		if x < minX {
			minX = x
		}
		if x > maxX {
			maxX = x
		}
		if y < minY {
			minY = y
		}
		if y > maxY {
			maxY = y
		}
		span, ok := byX[x]
		if !ok {
			span = [2]int64{y, y}
		}
		if y < span[0] {
			span[0] = y
		}
		if y > span[1] {
			span[1] = y
		}
		byX[x] = span
		span, ok = byY[y]
		if !ok {
			span = [2]int64{x, x}
		}
		if x < span[0] {
			span[0] = x
		}
		if x > span[1] {
			span[1] = x
		}
		byY[y] = span
	}
	var best int64
	for x, span := range byX {
		height := x - minX
		if maxX-x > height {
			height = maxX - x
		}
		if cand := (span[1] - span[0]) * height; cand > best {
			best = cand
		}
	}
	for y, span := range byY {
		height := y - minY
		if maxY-y > height {
			height = maxY - y
		}
		if cand := (span[1] - span[0]) * height; cand > best {
			best = cand
		}
	}
	if best == 0 {
		return -1
	}
	return best
}

func main() {
	var check int64
	for c := int64(0); c < 20; c++ {
		coords := make([][]int64, 0, 100000)
		for i := int64(0); i < 100000; i++ {
			idx := (i*7919 + c*104729) % 1000000
			coords = append(coords, []int64{idx%1000 + 1, idx/1000 + 1})
		}
		got := maxTriangleArea(coords)
		check = (check*131 + (got+1)%1000000007) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
