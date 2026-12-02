// LeetCode #3127 bench -- the ★ arm: each of the four 2 x 2 squares has
// its black cells counted; one change makes it one colour unless it is
// two and two.
package main

import "fmt"

func canMakeSquare(grid [][]rune) bool {
	steps := [4][2]int{{0, 0}, {0, 1}, {1, 0}, {1, 1}}
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			black := 0
			for _, d := range steps {
				if grid[i+d[0]][j+d[1]] == 'B' {
					black++
				}
			}
			if black != 2 {
				return true
			}
		}
	}
	return false
}

func main() {
	rounds := int64(10000)
	grids := make([][][]rune, 512)
	for bits := range grids {
		g := make([][]rune, 3)
		for i := range g {
			g[i] = make([]rune, 3)
			for j := range g[i] {
				if (bits>>(3*i+j))&1 == 1 {
					g[i][j] = 'B'
				} else {
					g[i][j] = 'W'
				}
			}
		}
		grids[bits] = g
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for bits, g := range grids {
			if canMakeSquare(g) {
				check = (check*31 + (int64(bits)+round)%512 + 1) % 1000000007
			}
		}
	}
	fmt.Printf("512 grids, %d rounds: checksum %d\n", rounds, check)
}
