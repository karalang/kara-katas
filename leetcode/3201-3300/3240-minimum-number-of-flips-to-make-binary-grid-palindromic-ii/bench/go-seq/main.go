// LeetCode #3240 -- with every row and every column a palindrome, the
// cells fall into groups of four mirrored across both middles, each
// made all 0s or all 1s for the fewer flips. An odd middle row or
// column pairs its cells two by two; a pair that differs costs a flip,
// and the pairs of 1s must hold a multiple of four 1s, which costs 2
// more only when no differing pair can be turned to fix the count. The
// centre cell of an odd by odd grid must be 0. O(m n)
package main

import "fmt"

func minFlips(grid [][]int64) int64 {
	m, n := len(grid), len(grid[0])
	flips := int64(0)
	for i := 0; i < m/2; i++ {
		for j := 0; j < n/2; j++ {
			ones := grid[i][j] + grid[i][n-1-j] + grid[m-1-i][j] + grid[m-1-i][n-1-j]
			flips += min(ones, 4-ones)
		}
	}
	// the cells of an odd middle row or column, in mirrored pairs
	differing, pairedOnes := int64(0), int64(0)
	if m%2 == 1 {
		row := m / 2
		for j := 0; j < n/2; j++ {
			if grid[row][j] != grid[row][n-1-j] {
				differing++
			} else if grid[row][j] == 1 {
				pairedOnes += 2
			}
		}
	}
	if n%2 == 1 {
		column := n / 2
		for i := 0; i < m/2; i++ {
			if grid[i][column] != grid[m-1-i][column] {
				differing++
			} else if grid[i][column] == 1 {
				pairedOnes += 2
			}
		}
	}
	if differing > 0 {
		flips += differing
	} else {
		flips += pairedOnes % 4
	}
	if m%2 == 1 && n%2 == 1 {
		flips += grid[m/2][n/2]
	}
	return flips
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomGrid(m, n, oneIn int64, seed *int64) [][]int64 {
	// an m by n grid, each cell a 1 one time in oneIn
	grid := make([][]int64, m)
	for r := range grid {
		grid[r] = make([]int64, n)
		for c := range grid[r] {
			if nextRandom(seed)%oneIn == 0 {
				grid[r][c] = 1
			}
		}
	}
	return grid
}

func main() {
	// 30 grids of up to 200000 cells, the constraints' most, 100 to 999
	// rows, a 1 one time in 2 to 5; all drawn before any is answered,
	// each answered 8 rounds over
	seed := int64(3240)
	grids := [][][]int64{}
	for t := 0; t < 30; t++ {
		m := 100 + nextRandom(&seed)%900
		oneIn := 2 + nextRandom(&seed)%4
		grids = append(grids, randomGrid(m, 200000/m, oneIn, &seed))
	}
	total, check := int64(0), int64(0)
	for round := 0; round < 8; round++ {
		for _, grid := range grids {
			flips := minFlips(grid)
			total += flips
			check = (check*31 + flips) % 1000000007
		}
	}
	fmt.Printf("30 grids of up to 200000 cells, 8 rounds: flip sum %d, checksum %d\n", total, check)
}
