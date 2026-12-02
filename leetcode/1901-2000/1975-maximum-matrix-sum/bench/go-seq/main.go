// LeetCode #1975 bench: ten 250 x 250 matrices of values from -10^5 to
// 10^5 drawn once; then 400 calls of the ★ arm, each on the matrix the
// checksum so far picks.
package main

import (
	"fmt"
	"math"
)

func maxMatrixSum(matrix [][]int64) int64 {
	// a flip of two neighbours moves a minus sign anywhere, two at a time,
	// so every minus can be cleared but one when their count is odd; that
	// one is left on the smallest magnitude
	var total, negatives int64
	smallest := int64(math.MaxInt64)
	for _, row := range matrix {
		for _, x := range row {
			a := x
			if a < 0 {
				a = -a
				negatives++
			}
			total += a
			if a < smallest {
				smallest = a
			}
		}
	}
	if negatives%2 == 0 {
		return total
	}
	return total - 2*smallest
}

var seed int64 = 1975

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	matrices := make([][][]int64, 10)
	for k := range matrices {
		m := make([][]int64, 250)
		for r := range m {
			row := make([]int64, 250)
			for c := range row {
				a := nextRandom()
				b := nextRandom()
				row[c] = (a*32768+b)%200001 - 100000
			}
			m[r] = row
		}
		matrices[k] = m
	}
	var check int64
	for i := 0; i < 400; i++ {
		check = (check*31 + maxMatrixSum(matrices[check%10])) % 1000000007
	}
	fmt.Printf("400 calls: checksum %d\n", check)
}
