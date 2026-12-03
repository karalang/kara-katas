// LeetCode #3257 -- O(m n), kata 3256's middle arm: name the rooks by
// row, top to bottom. For every row that could hold the middle rook,
// the rook above needs only the best value each column reaches in the
// rows above, and only the three best of those columns; the same
// below. Prefix and suffix tops are kept as running per-column maxima,
// and each middle row tries its own top three against them: 27
// combinations a row.

package main

import (
	"fmt"
	"math"
)

type cell struct {
	value int64
	col   int
}

func topThree(values []int64) []cell {
	// the three largest entries, as (value, column), best first
	top := []cell{}
	for col, v := range values {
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
	n := len(board[0])
	// below[r]: the top three column maxima over rows r+1 .. m-1
	below := make([][]cell, m)
	columnBest := make([]int64, n)
	for c := range columnBest {
		columnBest[c] = math.MinInt64
	}
	for r := m - 1; r >= 1; r-- {
		for c := 0; c < n; c++ {
			columnBest[c] = max(columnBest[c], board[r][c])
		}
		below[r-1] = topThree(columnBest)
	}
	best := int64(math.MinInt64)
	columnAbove := append([]int64(nil), board[0]...)
	for r := 1; r < m-1; r++ {
		above := topThree(columnAbove)
		middle := topThree(board[r])
		for _, x := range above {
			for _, y := range middle {
				if y.col == x.col {
					continue
				}
				for _, z := range below[r] {
					if z.col != x.col && z.col != y.col && x.value+y.value+z.value > best {
						best = x.value + y.value + z.value
					}
				}
			}
		}
		for c := 0; c < n; c++ {
			columnAbove[c] = max(columnAbove[c], board[r][c])
		}
	}
	return best
}

var seed int64 = 3257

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
	// 16 boards of 500 rows by 500 columns, the constraints' most, with
	// values from -10^9 to 10^9, all drawn before any is answered
	boards := make([][][]int64, 0, 16)
	for b := 0; b < 16; b++ {
		boards = append(boards, randomBoard(500, 500, -1000000000, 1000000000))
	}
	total, check := int64(0), int64(0)
	for _, board := range boards {
		best := maximumValueSum(board)
		total += best
		check = (check*31 + best + 3000000000) % 1000000007
	}
	fmt.Printf("16 boards of 500 by 500: best sum %d, checksum %d\n", total, check)
}
