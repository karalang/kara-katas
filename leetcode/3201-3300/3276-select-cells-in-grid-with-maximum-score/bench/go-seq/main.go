// LeetCode #3276 -- the bench, in Go, the same as score.kara: over the
// values, with the rows used as a mask, best[m] the largest score using
// exactly the rows in m.
package main

import "fmt"

func maxScore(grid [][]int64) int64 {
	rows := len(grid)
	var most int64
	for _, row := range grid {
		for _, v := range row {
			if v > most {
				most = v
			}
		}
	}
	holders := make([]int64, most+1)
	for r, row := range grid {
		for _, v := range row {
			holders[v] |= 1 << r
		}
	}
	full := 1 << rows
	best := make([]int64, full)
	for m := range best {
		best[m] = -1
	}
	best[0] = 0
	for v := int64(1); v <= most; v++ {
		if holders[v] == 0 {
			continue
		}
		before := append([]int64(nil), best...)
		for mask := 0; mask < full; mask++ {
			if before[mask] < 0 {
				continue
			}
			for r := 0; r < rows; r++ {
				if holders[v]>>r&1 == 1 && mask>>r&1 == 0 {
					next := mask | 1<<r
					if before[mask]+v > best[next] {
						best[next] = before[mask] + v
					}
				}
			}
		}
	}
	var answer int64
	for _, b := range best {
		if b > answer {
			answer = b
		}
	}
	return answer
}

var seed int64 = 3276

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 100 grids of 10 by 10, the constraints' most, values from 1 to
	// 100, all drawn before any is answered
	grids := make([][][]int64, 0, 100)
	for g := 0; g < 100; g++ {
		grid := make([][]int64, 10)
		for r := range grid {
			grid[r] = make([]int64, 10)
			for c := range grid[r] {
				grid[r][c] = 1 + nextRandom()%100
			}
		}
		grids = append(grids, grid)
	}
	var total, check int64
	for _, grid := range grids {
		score := maxScore(grid)
		total += score
		check = (check*31 + score) % 1000000007
	}
	fmt.Printf("100 grids of 10 by 10: score sum %d, checksum %d\n", total, check)
}
