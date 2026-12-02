// LeetCode #2684: Maximum Number of Moves in a Grid -- benchmark. The ★
// arm's walk: the rows the walk can stand on carried a column at a time.
// The same workload as moves.kara, moves.rs, moves.c and moves.py.
package main

import "fmt"

func maxMoves(grid [][]int64) int64 {
	m := len(grid)
	n := len(grid[0])
	here := make([]bool, m)
	for r := range here {
		here[r] = true
	}
	var moves int64
	for c := 0; c < n-1; c++ {
		next := make([]bool, m)
		any := false
		for r := 0; r < m; r++ {
			if here[r] {
				for nr := r - 1; nr <= r+1; nr++ {
					if nr >= 0 && nr < m && grid[nr][c+1] > grid[r][c] {
						next[nr] = true
						any = true
					}
				}
			}
		}
		if !any {
			break
		}
		here = next
		moves++
	}
	return moves
}

var seed int64 = 2684

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	m, n := 300, 300
	grid := make([][]int64, m)
	for r := 0; r < m; r++ {
		grid[r] = make([]int64, n)
		for c := 0; c < n; c++ {
			grid[r][c] = 4*int64(c) + nextRandom()%6
		}
	}
	var check int64
	for pass := int64(0); pass < 600; pass++ {
		for k := 0; k < 300; k++ {
			r := nextRandom() % int64(m)
			c := nextRandom() % int64(n)
			grid[r][c] = 4*c + nextRandom()%6
		}
		check = (check*1009 + maxMoves(grid) + pass) % 1000000007
	}
	fmt.Printf("600 passes over a 300 by 300 grid: checksum %d\n", check)
}
