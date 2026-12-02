// LeetCode #2679: Sum in a Matrix -- benchmark. The ★ arm's sum: a copy
// of each row sorted, and the largest of each column of the sorted rows
// added. The same workload as matrix.kara.
package main

import (
	"fmt"
	"sort"
)

func matrixSum(nums [][]int64) int64 {
	rows := make([][]int64, len(nums))
	for r, row := range nums {
		rows[r] = append([]int64(nil), row...)
		sort.Slice(rows[r], func(i, j int) bool { return rows[r][i] < rows[r][j] })
	}
	var score int64
	for c := range rows[0] {
		var largest int64
		for _, row := range rows {
			if row[c] > largest {
				largest = row[c]
			}
		}
		score += largest
	}
	return score
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const m, n = 300, 500
	var seed int64 = 2679
	nums := make([][]int64, m)
	for r := range nums {
		nums[r] = make([]int64, n)
		for c := range nums[r] {
			nums[r][c] = nextRandom(&seed) % 1001
		}
	}
	var check int64
	for pass := int64(0); pass < 150; pass++ {
		for j := 0; j < 1000; j++ {
			r := nextRandom(&seed) % m
			c := nextRandom(&seed) % n
			nums[r][c] = nextRandom(&seed) % 1001
		}
		check = (check*1009 + matrixSum(nums) + pass) % 1000000007
	}
	fmt.Printf("150 passes over a 300 by 500 matrix: checksum %d\n", check)
}
