// LeetCode #2923: Find Champion I -- the bench's Go mirror (see
// ../champion.kara).
package main

import "fmt"

var seed int64 = 2923

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func findChampion(grid [][]int64) int64 {
	n := int64(len(grid))
	for i, row := range grid {
		var sum int64
		for _, x := range row {
			sum += x
		}
		if sum == n-1 {
			return int64(i)
		}
	}
	return -1
}

func main() {
	const count, rounds, n = 2000, 50, 100
	cases := make([][][]int64, count)
	for c := range cases {
		strength := make([]int, n)
		for i := range strength {
			strength[i] = i
		}
		for i := n - 1; i >= 1; i-- {
			j := nextRandom() % int64(i+1)
			strength[i], strength[j] = strength[j], strength[i]
		}
		grid := make([][]int64, n)
		for i := range grid {
			grid[i] = make([]int64, n)
			for j := range grid[i] {
				if strength[i] > strength[j] {
					grid[i][j] = 1
				}
			}
		}
		cases[c] = grid
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, grid := range cases {
			check = (check*31 + findChampion(grid) + round) % 1000000007
		}
	}
	fmt.Printf("%d tournaments of %d, %d rounds: checksum %d\n", count, n, rounds, check)
}
