// LeetCode #3529 bench -- Go: the star
// arm (KMP on both flattenings,
// difference-array marking) on 40 grids
// of 200 x 500 cells over the letters
// a..b drawn by the LCG (seed 3529; an
// 8-letter pattern over a..b is drawn
// first). Generation is inside the
// timed region. The checksum folds in
// each grid's answer as
// check = (check * 131 + answer) %
// 1000000007.
package main

import "fmt"

func kmpPrefix(pattern []byte) []int64 {
	pi := make([]int64, len(pattern))
	var j int64
	for i := 1; i < len(pattern); i++ {
		for j > 0 && pattern[i] != pattern[j] {
			j = pi[j-1]
		}
		if pattern[i] == pattern[j] {
			j++
		}
		pi[i] = j
	}
	return pi
}

func kmpMarked(text []byte, pattern []byte,
	pi []int64) []bool {
	total := len(text)
	plen := len(pattern)
	diff := make([]int64, total+1)
	var j int64
	for i := 0; i < total; i++ {
		for j > 0 && text[i] != pattern[j] {
			j = pi[j-1]
		}
		if text[i] == pattern[j] {
			j++
		}
		if int(j) == plen {
			diff[i+1-plen]++
			diff[i+1]--
			j = pi[j-1]
		}
	}
	marked := make([]bool, total)
	var cover int64
	for i := 0; i < total; i++ {
		cover += diff[i]
		marked[i] = cover > 0
	}
	return marked
}

func countCells(grid []string,
	pattern string) int64 {
	rows := len(grid)
	if rows == 0 {
		return 0
	}
	cols := len(grid[0])
	total := rows * cols
	plen := len(pattern)
	if cols == 0 || plen == 0 || plen > total {
		return 0
	}
	pat := []byte(pattern)
	pi := kmpPrefix(pat)
	horizText := make([]byte, 0, total)
	for _, row := range grid {
		horizText = append(horizText, row...)
	}
	horiz := kmpMarked(horizText, pat, pi)
	vertText := make([]byte, 0, total)
	for c := 0; c < cols; c++ {
		for r := 0; r < rows; r++ {
			vertText = append(vertText,
				grid[r][c])
		}
	}
	vert := kmpMarked(vertText, pat, pi)
	var answer int64
	for pos := 0; pos < total; pos++ {
		cell := (pos%rows)*cols + pos/rows
		if horiz[cell] && vert[pos] {
			answer++
		}
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3529
	patBytes := make([]byte, 0, 8)
	for i := 0; i < 8; i++ {
		pick := nextRandom(&seed) % 2
		patBytes = append(patBytes,
			byte(97+pick))
	}
	pattern := string(patBytes)
	var check int64
	for g := 0; g < 40; g++ {
		grid := make([]string, 0, 200)
		for row := 0; row < 200; row++ {
			bytes := make([]byte, 0, 500)
			for col := 0; col < 500; col++ {
				pick := nextRandom(&seed) % 2
				bytes = append(bytes,
					byte(97+pick))
			}
			grid = append(grid, string(bytes))
		}
		check = (check*131 +
			countCells(grid, pattern)) %
			1000000007
	}
	fmt.Printf("40 grids: checksum %d\n", check)
}
