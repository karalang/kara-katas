// LeetCode #3531 bench -- Go: the star
// arm (row and column extents in arrays)
// on 40 cities of n = 1000 with 50000
// buildings each. Buildings are placed
// by a coprime-step permutation of the
// 1000000 cells: cell (start + i *
// 99991) % 1000000 for i in 0..50000,
// with start drawn per city from the LCG
// (seed 3531); 99991 is coprime to
// 1000000, so the cells are distinct.
// Generation is inside the timed region.
// The checksum folds in each city's
// covered count.
package main

import "fmt"

func countCoveredBuildings(n int64, buildings [][]int64) int64 {
	rowMin := make([]int64, n+1)
	rowMax := make([]int64, n+1)
	colMin := make([]int64, n+1)
	colMax := make([]int64, n+1)
	for i := range rowMin {
		rowMin[i] = n + 1
		colMin[i] = n + 1
	}
	for _, b := range buildings {
		x := b[0]
		y := b[1]
		if y < rowMin[x] {
			rowMin[x] = y
		}
		if y > rowMax[x] {
			rowMax[x] = y
		}
		if x < colMin[y] {
			colMin[y] = x
		}
		if x > colMax[y] {
			colMax[y] = x
		}
	}
	var covered int64
	for _, b := range buildings {
		x := b[0]
		y := b[1]
		if rowMin[x] < y && y < rowMax[x] &&
			colMin[y] < x && x < colMax[y] {
			covered++
		}
	}
	return covered
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func foldAnswer(check int64, answer int64) int64 {
	return (check*131 + answer + 1) % 1000000007
}

func main() {
	var seed int64 = 3531
	var check int64
	for city := 0; city < 40; city++ {
		start := nextRandom(&seed) % 1000000
		buildings := make([][]int64, 0, 50000)
		for i := int64(0); i < 50000; i++ {
			cell := (start + i*99991) % 1000000
			buildings = append(buildings,
				[]int64{cell/1000 + 1, cell%1000 + 1})
		}
		check = foldAnswer(check,
			countCoveredBuildings(1000, buildings))
	}
	fmt.Printf("40 cities: checksum %d\n", check)
}
