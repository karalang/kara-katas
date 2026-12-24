// LeetCode #3453 bench -- Go: the star arm (binary search on
// the line height, 60 literal area-below passes per case) on
// 100 random cases from the LCG: 1000..2000 squares each, x
// and y in 0..999999, side in 1..1000. The checksum folds in
// each answer scaled to 5 decimals.
package main

import (
	"fmt"
	"math"
)

func areaBelow(squares [][]int64, line float64) float64 {
	below := 0.0
	for _, s := range squares {
		side := float64(s[2])
		height := math.Min(math.Max(line-float64(s[1]), 0.0), side)
		below += side * height
	}
	return below
}

func separateSquaresI(squares [][]int64) float64 {
	total := 0.0
	lo := float64(squares[0][1])
	hi := float64(squares[0][1] + squares[0][2])
	for _, s := range squares {
		side := float64(s[2])
		total += side * side
		lo = math.Min(lo, float64(s[1]))
		hi = math.Max(hi, float64(s[1]+s[2]))
	}
	half := total / 2.0
	for it := 0; it < 60; it++ {
		mid := (lo + hi) / 2.0
		if areaBelow(squares, mid) < half {
			lo = mid
		} else {
			hi = mid
		}
	}
	return hi
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3453
	var check int64
	for c := 0; c < 100; c++ {
		n := 1000 + nextRandom(&seed)%1001
		squares := make([][]int64, 0, n)
		for v := int64(0); v < n; v++ {
			x := nextRandom(&seed) % 1000000
			y := nextRandom(&seed) % 1000000
			side := 1 + nextRandom(&seed)%1000
			squares = append(squares, []int64{x, y, side})
		}
		scaled := int64(separateSquaresI(squares)*100000.0 + 0.500001)
		check = (check*131 + scaled) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
