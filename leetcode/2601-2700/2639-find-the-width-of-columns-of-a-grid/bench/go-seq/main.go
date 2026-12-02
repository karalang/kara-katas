// LeetCode #2639: Find the Width of Columns of a Grid -- the ★ arm in Go,
// benched: each number's digits counted by dividing by 10, one more for a
// minus sign, the longest in each column, and the same workload as
// width.kara.
package main

import "fmt"

var seed int64 = 2639

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func number() int64 {
	digits := nextRandom()%9 + 1
	bound := int64(1)
	for k := int64(0); k < digits; k++ {
		bound *= 10
	}
	hi := nextRandom()
	x := (hi*32768 + nextRandom()) % bound
	if nextRandom()%2 == 0 {
		return x
	}
	return -x
}

func length(x int64) int64 {
	digits := int64(1)
	rest := x
	if rest < 0 {
		rest = -rest
	}
	rest /= 10
	for rest > 0 {
		digits++
		rest /= 10
	}
	if x < 0 {
		return digits + 1
	}
	return digits
}

func findColumnWidth(grid [][]int64) []int64 {
	widths := make([]int64, len(grid[0]))
	for _, row := range grid {
		for j, x := range row {
			if l := length(x); l > widths[j] {
				widths[j] = l
			}
		}
	}
	return widths
}

func main() {
	const n = 200
	grid := make([][]int64, n)
	for i := range grid {
		grid[i] = make([]int64, n)
		for j := range grid[i] {
			grid[i][j] = number()
		}
	}
	var check int64
	for pass := int64(0); pass < 1000; pass++ {
		for k := 0; k < 50; k++ {
			i := nextRandom() % n
			j := nextRandom() % n
			grid[i][j] = number()
		}
		var total int64
		for _, w := range findColumnWidth(grid) {
			total += w
		}
		check = (check*31 + total + pass) % 1000000007
	}
	fmt.Printf("1000 passes over a 200 by 200 grid: checksum %d\n", check)
}
