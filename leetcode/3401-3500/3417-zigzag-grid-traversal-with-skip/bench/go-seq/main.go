// LeetCode #3417 bench -- Go: the star arm (index
// arithmetic over the even zigzag positions) on 60
// grids from the LCG, each 300x300 with values
// 1..2500. That is far beyond the constraint maximum
// of 50x50 -- bench only, so the traversal itself is
// measurable. The checksum folds in each answer's
// length, then each kept value. Generation is inside
// the timed region.
package main

import "fmt"

func zigzagTraversal(grid [][]int64) []int64 {
	if len(grid) == 0 || len(grid[0]) == 0 {
		return nil
	}
	n := int64(len(grid[0]))
	total := int64(len(grid)) * n
	ans := make([]int64, 0, (total+1)/2)
	for p := int64(0); p < total; p += 2 {
		r := p / n
		off := p % n
		if r%2 == 0 {
			ans = append(ans, grid[r][off])
		} else {
			ans = append(ans, grid[r][n-1-off])
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3417
	var check int64
	for g := 0; g < 60; g++ {
		grid := make([][]int64, 0, 300)
		for i := 0; i < 300; i++ {
			row := make([]int64, 0, 300)
			for j := 0; j < 300; j++ {
				row = append(row, 1+nextRandom(&seed)%2500)
			}
			grid = append(grid, row)
		}
		ans := zigzagTraversal(grid)
		check = (check*131 + int64(len(ans))) % 1000000007
		for _, v := range ans {
			check = (check*131 + v) % 1000000007
		}
	}
	fmt.Printf("60 grids: checksum %d\n", check)
}
