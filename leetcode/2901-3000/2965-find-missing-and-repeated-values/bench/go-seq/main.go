// LeetCode #2965: Find Missing and Repeated Values -- Go mirror of
// values.kara (★): a count for every value from 1 to n^2; the repeated
// one is counted twice and the missing one never.
package main

import "fmt"

func findMissingAndRepeatedValues(grid [][]int64) [2]int64 {
	n := int64(len(grid))
	seen := make([]int64, n*n+1)
	for _, row := range grid {
		for _, x := range row {
			seen[x]++
		}
	}
	var answer [2]int64
	for v := int64(1); v <= n*n; v++ {
		if seen[v] == 2 {
			answer[0] = v
		} else if seen[v] == 0 {
			answer[1] = v
		}
	}
	return answer
}

var seed int64 = 2965

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(n int64) [][]int64 {
	values := make([]int64, n*n)
	for i := range values {
		values[i] = int64(i) + 1
	}
	for i := n*n - 1; i >= 1; i-- {
		j := nextRandom() % (i + 1)
		values[i], values[j] = values[j], values[i]
	}
	gone := nextRandom() % (n * n)
	twice := (gone + 1 + nextRandom()%(n*n-1)) % (n * n)
	values[gone] = values[twice]
	grid := make([][]int64, n)
	for r := int64(0); r < n; r++ {
		grid[r] = values[r*n : r*n+n]
	}
	return grid
}

func main() {
	const count, rounds = 2000, 5
	grids := make([][][]int64, count)
	for c := range grids {
		grids[c] = draw(50)
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, grid := range grids {
			found := findMissingAndRepeatedValues(grid)
			check = (check*31 + found[0]*101 + found[1] + round) % 1000000007
		}
	}
	fmt.Printf("%d grids of 50 x 50, %d rounds: checksum %d\n", count, rounds, check)
}
