// LeetCode #2906: Construct Product Matrix -- the bench's Go mirror (see
// ../product.kara).
package main

import "fmt"

const mod = 12345

var seed int64 = 2906

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func constructProductMatrix(grid [][]int64) [][]int64 {
	n, m := len(grid), len(grid[0])
	answer := make([][]int64, n)
	for i := range answer {
		answer[i] = make([]int64, m)
	}
	var after int64 = 1
	for i := n - 1; i >= 0; i-- {
		for j := m - 1; j >= 0; j-- {
			answer[i][j] = after
			after = after * (grid[i][j] % mod) % mod
		}
	}
	var before int64 = 1
	for i := 0; i < n; i++ {
		for j := 0; j < m; j++ {
			answer[i][j] = answer[i][j] * before % mod
			before = before * (grid[i][j] % mod) % mod
		}
	}
	return answer
}

func main() {
	const count, rounds, cells = 60, 5, 100000
	shapes := []int{1, 2, 10, 100, 1000, 100000}
	grids := make([][][]int64, 0, count)
	for c := 0; c < count; c++ {
		n := shapes[c%6]
		grid := make([][]int64, n)
		for i := range grid {
			grid[i] = make([]int64, cells/n)
			for j := range grid[i] {
				a := nextRandom()
				x := 1 + 15*((a*32768+nextRandom())%66666666)
				if x%823 == 0 {
					x += 15
				}
				grid[i][j] = x
			}
		}
		if c%2 == 1 {
			grid[0][0] *= 3
		}
		grids = append(grids, grid)
	}
	var zeros, check int64
	for round := int64(0); round < rounds; round++ {
		for _, grid := range grids {
			for _, row := range constructProductMatrix(grid) {
				for _, x := range row {
					if x == 0 {
						zeros++
					}
					check = (check*31 + x + round) % 1000000007
				}
			}
		}
	}
	fmt.Printf("%d grids of %d, %d rounds: %d cells zero, checksum %d\n", count, cells, rounds, zeros, check)
}
