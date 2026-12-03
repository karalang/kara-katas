// LeetCode #3256 -- three rooks in three different rows and columns.
// In any best placement, each rook can be moved to one of the three
// best cells of its own row: the other two rooks block at most two
// columns, so one of the row's top three is free and no worse. So each
// row keeps its top three cells, found in one pass, and every triple
// of rows tries its 27 combinations. O(m n + m^3)

package main

import (
	"fmt"
	"math"
)

type cell struct {
	value int64
	col   int
}

func topThree(row []int64) []cell {
	// the three largest cells of the row, as (value, column), best first
	top := []cell{}
	for col, v := range row {
		top = append(top, cell{v, col})
		i := len(top) - 1
		for i > 0 && top[i].value > top[i-1].value {
			top[i], top[i-1] = top[i-1], top[i]
			i--
		}
		if len(top) > 3 {
			top = top[:3]
		}
	}
	return top
}

func maximumValueSum(board [][]int64) int64 {
	m := len(board)
	tops := make([][]cell, 0, m)
	for _, row := range board {
		tops = append(tops, topThree(row))
	}
	best := int64(math.MinInt64)
	for r1 := 0; r1 < m; r1++ {
		for r2 := r1 + 1; r2 < m; r2++ {
			for r3 := r2 + 1; r3 < m; r3++ {
				for _, x := range tops[r1] {
					for _, y := range tops[r2] {
						if y.col == x.col {
							continue
						}
						for _, z := range tops[r3] {
							if z.col != x.col && z.col != y.col && x.value+y.value+z.value > best {
								best = x.value + y.value + z.value
							}
						}
					}
				}
			}
		}
	}
	return best
}

var seed int64 = 3256

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomBoard(m, n int, low, high int64) [][]int64 {
	// an m by n board of values from low to high; a value is drawn from
	// two random numbers, since one reaches only 32767
	board := make([][]int64, 0, m)
	for r := 0; r < m; r++ {
		row := make([]int64, 0, n)
		for c := 0; c < n; c++ {
			a := nextRandom()
			b := nextRandom()
			row = append(row, low+(a*32768+b)%(high-low+1))
		}
		board = append(board, row)
	}
	return board
}

func main() {
	// 10 boards of 100 rows by 100 columns, the constraints' most, with
	// values from -10^9 to 10^9, all drawn before any is answered
	boards := make([][][]int64, 0, 10)
	for b := 0; b < 10; b++ {
		boards = append(boards, randomBoard(100, 100, -1000000000, 1000000000))
	}
	total, check := int64(0), int64(0)
	for _, board := range boards {
		best := maximumValueSum(board)
		total += best
		check = (check*31 + best + 3000000000) % 1000000007
	}
	fmt.Printf("10 boards of 100 by 100: best sum %d, checksum %d\n", total, check)
}
