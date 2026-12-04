// LeetCode #3311 -- the bench, in Go, the same as grid.kara: a corner of
// the fewest neighbours, the first row walked from it to the unplaced
// neighbour of fewest neighbours until a node with as few as the corner
// closes it, and each later row the unplaced neighbours of the row
// above.
package main

import "fmt"

func constructGridLayout(n int64, edges [][]int64) [][]int64 {
	near := make([][]int64, n)
	for _, e := range edges {
		near[e[0]] = append(near[e[0]], e[1])
		near[e[1]] = append(near[e[1]], e[0])
	}
	corner := int64(0)
	for x := int64(0); x < n; x++ {
		if len(near[x]) < len(near[corner]) {
			corner = x
		}
	}
	placed := make([]bool, n)
	row := []int64{corner}
	placed[corner] = true
	x := corner
	for {
		next := int64(-1)
		for _, y := range near[x] {
			if !placed[y] && (next < 0 || len(near[y]) < len(near[next])) {
				next = y
			}
		}
		x = next
		row = append(row, x)
		placed[x] = true
		if len(near[x]) == len(near[corner]) {
			break
		}
	}
	grid := [][]int64{row}
	width := int64(len(row))
	for r := int64(1); r < n/width; r++ {
		below := []int64{}
		for _, x := range grid[len(grid)-1] {
			for _, y := range near[x] {
				if !placed[y] {
					placed[y] = true
					below = append(below, y)
					break
				}
			}
		}
		grid = append(grid, below)
	}
	return grid
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func layout(rows, cols int64, seed *int64) [][]int64 {
	n := rows * cols
	label := make([]int64, n)
	for i := range label {
		label[i] = int64(i)
	}
	for i := n - 1; i >= 1; i-- {
		j := nextRandom(seed) % (i + 1)
		label[i], label[j] = label[j], label[i]
	}
	edges := [][]int64{}
	for r := int64(0); r < rows; r++ {
		for c := int64(0); c < cols; c++ {
			x := label[r*cols+c]
			if c+1 < cols {
				edges = append(edges, []int64{x, label[r*cols+c+1]})
			}
			if r+1 < rows {
				edges = append(edges, []int64{x, label[(r+1)*cols+c]})
			}
		}
	}
	for i := int64(len(edges)) - 1; i >= 1; i-- {
		j := nextRandom(seed) % (i + 1)
		edges[i], edges[j] = edges[j], edges[i]
	}
	return edges
}

type grid struct {
	n     int64
	edges [][]int64
}

func main() {
	// 18 grids of 50000 nodes, the constraints' most, three of each shape
	// from 1 by 50000 to 200 by 250, labels shuffled and edges in a random
	// order, all drawn before any is answered
	seed := int64(3311)
	shapes := [][2]int64{{1, 50000}, {2, 25000}, {10, 5000}, {50, 1000}, {100, 500}, {200, 250}}
	cases := []grid{}
	for round := 0; round < 3; round++ {
		for _, s := range shapes {
			cases = append(cases, grid{s[0] * s[1], layout(s[0], s[1], &seed)})
		}
	}
	check, cells := int64(0), int64(0)
	for _, c := range cases {
		g := constructGridLayout(c.n, c.edges)
		for _, row := range g {
			for _, x := range row {
				check = (check*31 + x + 1) % 1000000007
			}
			cells += int64(len(row))
		}
	}
	fmt.Printf("%d grids of 50000 nodes: %d cells, checksum %d\n", len(cases), cells, check)
}
