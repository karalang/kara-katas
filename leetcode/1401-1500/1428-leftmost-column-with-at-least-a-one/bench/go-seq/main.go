// LeetCode #1428 bench -- Go: the star arm (staircase) on 20 rounds
// of a 500x500 sorted binary matrix, LCG-drawn row thresholds.
package main

import "fmt"

func leftmostColumn(matrix [][]int32) int32 {
	if len(matrix) == 0 {
		return -1
	}
	row := 0
	col := len(matrix[0]) - 1
	answer := -1
	for row < len(matrix) && col >= 0 {
		if matrix[row][col] == 1 {
			answer = col
			col--
		} else {
			row++
		}
	}
	return int32(answer)
}

func main() {
	var seed int64 = 1428
	var check int64
	for round := 0; round < 20; round++ {
		matrix := make([][]int32, 500)
		for i := range matrix {
			seed = (seed*1103515245 + 12345) % 2147483648
			firstOne := int((seed / 65536) % 501)
			row := make([]int32, 500)
			for j := range row {
				if j >= firstOne {
					row[j] = 1
				}
			}
			matrix[i] = row
		}
		check = (check*131 + int64(leftmostColumn(matrix)) + 1) % 1000000007
	}
	fmt.Printf("20 rounds of 500x500 matrix: checksum %d\n", check)
}
