// LeetCode #3568 bench -- Go: the
// star arm (breadth-first search over
// (cell, collected-litter mask) with
// best-energy dominance, directions
// up, right, down, left) on 100 grids
// of 12x12 generated in the loop from
// the LCG (seed 3568): energy uniform
// in 7..12, the 144 cells shuffled by
// Fisher-Yates draws, the start and
// 10 litter placed on the first
// eleven shuffled cells, and each
// remaining cell an obstacle with
// probability 2/10, a reset with
// probability 1/10, else empty.
// Generation is inside the timed
// region for every implementation.
// The sink folds each answer as check
// = (check * 131 + got + 1) %
// 1000000007, the +1 keeping -1
// answers distinct in the fold.

package main

import "fmt"

var dirs = [4][2]int64{{-1, 0}, {0, 1}, {1, 0}, {0, -1}}

func minMoves(classroom []string, energy int64) int64 {
	if len(classroom) == 0 || len(classroom[0]) == 0 {
		return -1
	}
	m := int64(len(classroom))
	n := int64(len(classroom[0]))
	kind := make([]int64, m*n)
	litter := make([]int64, m*n)
	for i := range litter {
		litter[i] = -1
	}
	var start int64 = -1
	var nl int64
	for i := int64(0); i < m; i++ {
		row := []rune(classroom[i])
		for j := int64(0); j < n; j++ {
			cell := i*n + j
			switch row[j] {
			case 'S':
				kind[cell] = 1
				start = cell
			case 'L':
				kind[cell] = 2
				litter[cell] = nl
				nl++
			case 'R':
				kind[cell] = 3
			case 'X':
				kind[cell] = 4
			}
		}
	}
	if nl == 0 {
		return 0
	}
	if start < 0 {
		return -1
	}
	full := (int64(1) << nl) - 1
	best := make([]int64, (m*n)<<nl)
	for i := range best {
		best[i] = -1
	}
	type state struct{ cell, mask, e, d int64 }
	queue := []state{{start, 0, energy, 0}}
	best[start<<nl] = energy
	for len(queue) > 0 {
		cur := queue[0]
		queue = queue[1:]
		if cur.mask == full {
			return cur.d
		}
		if cur.e == 0 {
			continue
		}
		r, c := cur.cell/n, cur.cell%n
		for _, dir := range dirs {
			x, y := r+dir[0], c+dir[1]
			if x < 0 || x >= m || y < 0 || y >= n {
				continue
			}
			v := x*n + y
			if kind[v] == 4 {
				continue
			}
			nmask := cur.mask
			if kind[v] == 2 {
				nmask = cur.mask | (int64(1) << litter[v])
			}
			ne := cur.e - 1
			if kind[v] == 3 {
				ne = energy
			}
			idx := (v << nl) | nmask
			if best[idx] >= ne {
				continue
			}
			best[idx] = ne
			queue = append(queue, state{v, nmask, ne, cur.d + 1})
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3568
	var check int64
	for tc := 0; tc < 100; tc++ {
		energy := 7 + nextRandom(&seed)%6
		cells := make([]int64, 144)
		for i := range cells {
			cells[i] = int64(i)
		}
		for i := int64(143); i > 0; i-- {
			j := nextRandom(&seed) % (i + 1)
			cells[i], cells[j] = cells[j], cells[i]
		}
		grid := make([][]rune, 12)
		for i := range grid {
			grid[i] = make([]rune, 12)
			for j := range grid[i] {
				grid[i][j] = '.'
			}
		}
		grid[cells[0]/12][cells[0]%12] = 'S'
		for v := 0; v < 10; v++ {
			cell := cells[1+v]
			grid[cell/12][cell%12] = 'L'
		}
		for idx := 11; idx < 144; idx++ {
			cell := cells[idx]
			draw := nextRandom(&seed) % 10
			if draw < 2 {
				grid[cell/12][cell%12] = 'X'
			} else if draw == 2 {
				grid[cell/12][cell%12] = 'R'
			}
		}
		rows := make([]string, 12)
		for i := range grid {
			rows[i] = string(grid[i])
		}
		got := minMoves(rows, energy)
		check = (check*131 + got + 1) % 1000000007
	}
	fmt.Printf("100 cases: checksum %d\n", check)
}
