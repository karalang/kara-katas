// LeetCode #3552 bench -- Go: the
// star arm (0-1 BFS with a deque,
// per-letter portal lists, each
// letter teleporting at most once)
// on 200 grids of 120x120 generated
// in the loop from the LCG (seed
// 3552). Each cell draws once: 15
// draws in 100 are walls, 2 are
// portals with the letter taken
// from the draw over 'A'..'Z', the
// rest are open; the start and goal
// cells are forced open after their
// draws. Generation is inside the
// timed region. The checksum folds
// in every answer as check = (check
// * 131 + got + 2) % 1000000007.

package main

import "fmt"

func minMoves(matrix []string) int64 {
	if len(matrix) == 0 {
		return -1
	}
	cells := make([][]byte, len(matrix))
	for i, row := range matrix {
		cells[i] = []byte(row)
	}
	m := int64(len(cells))
	n := int64(len(cells[0]))
	if n == 0 {
		return -1
	}
	var portals [26][]int64
	for i := int64(0); i < m; i++ {
		for j := int64(0); j < n; j++ {
			ch := cells[i][j]
			if ch >= 'A' && ch <= 'Z' {
				portals[ch-'A'] = append(
					portals[ch-'A'], i*n+j)
			}
		}
	}
	dist := make([]int64, m*n)
	for u := range dist {
		dist[u] = -1
	}
	dist[0] = 0
	var used [26]bool
	// Deque as a linear buffer with
	// headroom both ways: teleport
	// targets go to the front (at most
	// one push per portal cell, each
	// letter closing once), walked-to
	// cells to the back.
	deque := make([]int64, 8*m*n)
	head := 2 * m * n
	tail := 2 * m * n
	deque[tail] = 0
	tail++
	dr := [4]int64{-1, 1, 0, 0}
	dc := [4]int64{0, 0, -1, 1}
	for head < tail {
		u := deque[head]
		head++
		d := dist[u]
		if u == m*n-1 {
			return d
		}
		i := u / n
		j := u % n
		ch := cells[i][j]
		if ch >= 'A' && ch <= 'Z' &&
				!used[ch-'A'] {
			used[ch-'A'] = true
			for _, v := range portals[ch-'A'] {
				if dist[v] < 0 || dist[v] > d {
					dist[v] = d
					head--
					deque[head] = v
				}
			}
		}
		for t := 0; t < 4; t++ {
			x := i + dr[t]
			y := j + dc[t]
			if x >= 0 && x < m && y >= 0 &&
					y < n && cells[x][y] != '#' {
				v := x*n + y
				if dist[v] < 0 ||
						dist[v] > d+1 {
					dist[v] = d + 1
					deque[tail] = v
					tail++
				}
			}
		}
	}
	return dist[m*n-1]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var size int64 = 120
	letters := "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
	var seed int64 = 3552
	var check int64
	for c := 0; c < 200; c++ {
		grid := make([]string, 0, size)
		for i := int64(0); i < size; i++ {
			row := make([]byte, 0, size)
			for j := int64(0); j < size; j++ {
				r := nextRandom(&seed)
				ch := byte('.')
				if r%100 < 15 {
					ch = '#'
				} else if r%100 < 17 {
					ch = letters[(r/100)%26]
				}
				if (i == 0 && j == 0) ||
						(i == size-1 &&
							j == size-1) {
					ch = '.'
				}
				row = append(row, ch)
			}
			grid = append(grid, string(row))
		}
		got := minMoves(grid)
		check = (check*131 + got + 2) %
			1000000007
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
