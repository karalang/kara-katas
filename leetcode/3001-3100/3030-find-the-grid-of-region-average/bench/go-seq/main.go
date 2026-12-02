// LeetCode #3030: Find the Grid of Region Average -- the bench twin of
// region.kara: every 3 by 3 window tried, its average added to each cell
// of a region, and a cell with any region given its sum over its count.
package main

import "fmt"

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func resultGrid(image [][]int64, threshold int64) [][]int64 {
	m, n := len(image), len(image[0])
	sum := make([][]int64, m)
	count := make([][]int64, m)
	for r := range sum {
		sum[r] = make([]int64, n)
		count[r] = make([]int64, n)
	}
	for i := 0; i < m-2; i++ {
		for j := 0; j < n-2; j++ {
			region := true
			var total int64
			for r := i; r < i+3; r++ {
				for c := j; c < j+3; c++ {
					total += image[r][c]
					if c+1 < j+3 && abs(image[r][c]-image[r][c+1]) > threshold {
						region = false
					}
					if r+1 < i+3 && abs(image[r][c]-image[r+1][c]) > threshold {
						region = false
					}
				}
			}
			if region {
				for r := i; r < i+3; r++ {
					for c := j; c < j+3; c++ {
						sum[r][c] += total / 9
						count[r][c]++
					}
				}
			}
		}
	}
	result := make([][]int64, m)
	for r := range result {
		result[r] = append([]int64(nil), image[r]...)
		for c := 0; c < n; c++ {
			if count[r][c] > 0 {
				result[r][c] = sum[r][c] / count[r][c]
			}
		}
	}
	return result
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, side, rounds = 10, 500, int64(3)
	seed := int64(3030)
	cases := make([][][]int64, count)
	for k := range cases {
		cases[k] = make([][]int64, side)
		for i := range cases[k] {
			cases[k][i] = make([]int64, side)
			for j := range cases[k][i] {
				cases[k][i][j] = (int64(i)*2 + int64(j)*3 + nextRandom(&seed)%8) % 256
			}
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, image := range cases {
			for _, row := range resultGrid(image, 10) {
				for _, v := range row {
					check = (check*31 + v + round) % 1000000007
				}
			}
		}
	}
	fmt.Printf("%d images of %d by %d, %d rounds: checksum %d\n", count, side, side, rounds, check)
}
