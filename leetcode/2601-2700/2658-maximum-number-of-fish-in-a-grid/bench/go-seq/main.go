// LeetCode #2658: Maximum Number of Fish in a Grid -- the ★ arm in Go,
// benched: each lake swept by a depth-first search with an explicit
// stack, the largest catch kept, and the same workload as fish.kara.
package main

import "fmt"

var seed int64 = 2658

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func cell() int64 {
	if nextRandom()%10 < 6 {
		return nextRandom()%10 + 1
	}
	return 0
}

type place struct{ i, j int64 }

func findMaxFish(grid [][]int64) int64 {
	m := int64(len(grid))
	n := int64(len(grid[0]))
	seen := make([][]bool, m)
	for i := range seen {
		seen[i] = make([]bool, n)
	}
	steps := [4]place{{-1, 0}, {1, 0}, {0, -1}, {0, 1}}
	var best int64
	for r := int64(0); r < m; r++ {
		for c := int64(0); c < n; c++ {
			if grid[r][c] == 0 || seen[r][c] {
				continue
			}
			seen[r][c] = true
			stack := []place{{r, c}}
			var total int64
			for len(stack) > 0 {
				p := stack[len(stack)-1]
				stack = stack[:len(stack)-1]
				total += grid[p.i][p.j]
				for _, d := range steps {
					a, b := p.i+d.i, p.j+d.j
					if a >= 0 && a < m && b >= 0 && b < n && grid[a][b] > 0 && !seen[a][b] {
						seen[a][b] = true
						stack = append(stack, place{a, b})
					}
				}
			}
			if total > best {
				best = total
			}
		}
	}
	return best
}

func main() {
	const size = 1000
	grid := make([][]int64, size)
	for i := range grid {
		grid[i] = make([]int64, size)
		for j := range grid[i] {
			grid[i][j] = cell()
		}
	}
	var check int64
	for pass := int64(0); pass < 20; pass++ {
		for k := 0; k < 1000; k++ {
			i := nextRandom() % size
			j := nextRandom() % size
			grid[i][j] = cell()
		}
		answer := findMaxFish(grid)
		check = (check*1009 + answer + pass) % 1000000007
	}
	fmt.Printf("20 passes over a 1000 by 1000 grid: checksum %d\n", check)
}
