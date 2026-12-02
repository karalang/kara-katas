// LeetCode #1992 bench: ten 300 by 300 grids of up to 3000 random
// rectangles of land, sides up to 20, drawn once; then 600 calls of the ★
// arm, each on the grid the checksum so far picks, the groups folded into
// the checksum in the order found.

package main

import "fmt"

func findFarmland(land [][]int64) [][]int64 {
	// the grid scanned row by row; the first cell of a group met is its
	// top left corner, as the groups are rectangles, and the group runs
	// down and right from it while the land does. Its cells are marked
	// seen, so no other cell of it starts a group
	m, n := len(land), len(land[0])
	seen := make([][]bool, m)
	for i := range seen {
		seen[i] = make([]bool, n)
	}
	groups := [][]int64{}
	for r := 0; r < m; r++ {
		for c := 0; c < n; c++ {
			if land[r][c] == 0 || seen[r][c] {
				continue
			}
			bottom := r
			for bottom+1 < m && land[bottom+1][c] == 1 {
				bottom++
			}
			right := c
			for right+1 < n && land[r][right+1] == 1 {
				right++
			}
			for i := r; i <= bottom; i++ {
				for j := c; j <= right; j++ {
					seen[i][j] = true
				}
			}
			groups = append(groups, []int64{int64(r), int64(c), int64(bottom), int64(right)})
		}
	}
	return groups
}

var seed int64 = 1992

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

// a 300 by 300 grid with up to 3000 random rectangles of land placed where
// each would touch no other, sides up to 20
func randomLand() [][]int64 {
	const m, n = 300, 300
	land := make([][]int64, m)
	for i := range land {
		land[i] = make([]int64, n)
	}
	for t := 0; t < 3000; t++ {
		r := nextRandom() % m
		c := nextRandom() % n
		h := 1 + nextRandom()%20
		w := 1 + nextRandom()%20
		r2, c2 := min(r+h-1, m-1), min(c+w-1, n-1)
		clear := true
		for i := max(r-1, 0); i < min(r2+2, m); i++ {
			for j := max(c-1, 0); j < min(c2+2, n); j++ {
				if land[i][j] == 1 {
					clear = false
				}
			}
		}
		if clear {
			for i := r; i <= r2; i++ {
				for j := c; j <= c2; j++ {
					land[i][j] = 1
				}
			}
		}
	}
	return land
}

func main() {
	grids := [][][]int64{}
	for s := 0; s < 10; s++ {
		grids = append(grids, randomLand())
	}
	var check int64
	for call := 0; call < 600; call++ {
		for _, g := range findFarmland(grids[check%10]) {
			for _, v := range g {
				check = (check*31 + v + 1) % 1000000007
			}
		}
	}
	fmt.Printf("600 calls: checksum %d\n", check)
}
