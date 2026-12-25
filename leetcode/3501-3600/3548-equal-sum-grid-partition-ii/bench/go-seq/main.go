// LeetCode #3548 bench -- Go: the star
// arm (prefix sums swept in both cut
// directions, a value-frequency map
// for each side of the cut, and the
// rectangle characterization of
// removable cells) on 200 grids of
// 60x60 cells, values 1..100000 drawn
// row by row from the LCG (seed 3548).
// Generation is inside the timed
// region. The checksum folds in every
// answer bit (1 for true, 0 for
// false) as check = (check * 131 +
// bit + 1) % 1000000007.

package main

import "fmt"

func bumpFreq(freq map[int64]int64,
	value int64, delta int64) {
	freq[value] += delta
}

// Can a cell of value `diff` be removed
// from the rectangle rows r0..r1,
// columns c0..c1 (whose cell values are
// counted in `freq`) leaving a non-empty
// connected remainder?
func removable(grid [][]int64,
	r0 int64, r1 int64,
	c0 int64, c1 int64,
	freq map[int64]int64,
	diff int64) bool {
	rows := r1 - r0
	cols := c1 - c0
	if rows >= 2 && cols >= 2 {
		return freq[diff] > 0
	}
	if rows == 1 && cols >= 2 {
		return grid[r0][c0] == diff ||
			grid[r0][c1-1] == diff
	}
	if cols == 1 && rows >= 2 {
		return grid[r0][c0] == diff ||
			grid[r1-1][c0] == diff
	}
	return false
}

func canPartitionGrid(
	grid [][]int64) bool {
	m := int64(len(grid))
	if m == 0 {
		return false
	}
	n := int64(len(grid[0]))
	var total int64
	for _, row := range grid {
		for _, x := range row {
			total += x
		}
	}
	// Horizontal cuts: the top section
	// grows one row at a time.
	topFreq := make(map[int64]int64)
	bottomFreq := make(map[int64]int64)
	for _, row := range grid {
		for _, x := range row {
			bumpFreq(bottomFreq, x, 1)
		}
	}
	var topSum int64
	for k := int64(1); k < m; k++ {
		for j := int64(0); j < n; j++ {
			v := grid[k-1][j]
			bumpFreq(topFreq, v, 1)
			bumpFreq(bottomFreq, v, -1)
			topSum += v
		}
		bottomSum := total - topSum
		if topSum == bottomSum {
			return true
		}
		if topSum > bottomSum &&
			removable(grid, 0, k, 0, n,
				topFreq,
				topSum-bottomSum) {
			return true
		}
		if bottomSum > topSum &&
			removable(grid, k, m, 0, n,
				bottomFreq,
				bottomSum-topSum) {
			return true
		}
	}
	// Vertical cuts: the left section
	// grows one column at a time.
	leftFreq := make(map[int64]int64)
	rightFreq := make(map[int64]int64)
	for _, row := range grid {
		for _, x := range row {
			bumpFreq(rightFreq, x, 1)
		}
	}
	var leftSum int64
	for k := int64(1); k < n; k++ {
		for i := int64(0); i < m; i++ {
			v := grid[i][k-1]
			bumpFreq(leftFreq, v, 1)
			bumpFreq(rightFreq, v, -1)
			leftSum += v
		}
		rightSum := total - leftSum
		if leftSum == rightSum {
			return true
		}
		if leftSum > rightSum &&
			removable(grid, 0, m, 0, k,
				leftFreq,
				leftSum-rightSum) {
			return true
		}
		if rightSum > leftSum &&
			removable(grid, 0, m, k, n,
				rightFreq,
				rightSum-leftSum) {
			return true
		}
	}
	return false
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3548
	var check int64
	for c := 0; c < 200; c++ {
		var grid [][]int64
		for i := 0; i < 60; i++ {
			var row []int64
			for j := 0; j < 60; j++ {
				row = append(row, 1+
					nextRandom(&seed)%
						100000)
			}
			grid = append(grid, row)
		}
		var bit int64
		if canPartitionGrid(grid) {
			bit = 1
		}
		check = (check*131 + bit + 1) %
			1000000007
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
