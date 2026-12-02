// LeetCode #1861: Rotating the Box -- the bench in Go: the ★ arm over 200
// calls on 10 boxes of 500 by 500 places, each a stone, an obstacle or
// empty at random, built once, each call's box drawn from the checksum so
// far. Each call is handed the box itself, not a copy.
package main

import "fmt"

func rotateTheBox(grid [][]byte) [][]byte {
	m := len(grid)
	n := len(grid[0])
	out := make([][]byte, n)
	for j := range out {
		out[j] = make([]byte, m)
		for i := range out[j] {
			out[j][i] = '.'
		}
	}
	for i := 0; i < m; i++ {
		land := n - 1
		for j := n - 1; j >= 0; j-- {
			c := grid[i][j]
			if c == '*' {
				out[j][m-1-i] = '*'
				land = j - 1
			} else if c == '#' {
				out[land][m-1-i] = '#'
				land--
			}
		}
	}
	return out
}

var seed int64 = 1861

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	boxes := make([][][]byte, 10)
	for b := 0; b < 10; b++ {
		walls := int64(2 + b)
		g := make([][]byte, 500)
		for i := range g {
			g[i] = make([]byte, 500)
			for j := range g[i] {
				r := nextRandom() % (walls * 2)
				if r == 0 {
					g[i][j] = '*'
				} else if r%2 == 0 {
					g[i][j] = '#'
				} else {
					g[i][j] = '.'
				}
			}
		}
		boxes[b] = g
	}
	var check int64
	for call := int64(0); call < 200; call++ {
		out := rotateTheBox(boxes[(check*7+call)%10])
		at := (check + call) % 500
		for _, c := range out[at] {
			check = (check*31 + int64(c)) % 1000000007
		}
	}
	fmt.Printf("200 calls: checksum %d\n", check)
}
