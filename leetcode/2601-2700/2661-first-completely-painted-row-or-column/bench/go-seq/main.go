// LeetCode #2661: First Completely Painted Row or Column -- the ★ arm in
// Go, benched: each number's row and column looked up from where it sits,
// a count per row and per column, the same workload as paint.kara.
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func shuffled(seed *int64, k int64) []int64 {
	p := make([]int64, k)
	for i := range p {
		p[i] = int64(i) + 1
	}
	for i := k - 1; i >= 1; i-- {
		j := place(seed, i+1)
		p[i], p[j] = p[j], p[i]
	}
	return p
}

type cell struct{ r, c int }

func firstCompleteIndex(arr []int64, mat [][]int64) int64 {
	m := len(mat)
	n := len(mat[0])
	whereAt := make([]cell, m*n+1)
	for r := 0; r < m; r++ {
		for c := 0; c < n; c++ {
			whereAt[mat[r][c]] = cell{r, c}
		}
	}
	rows := make([]int, m)
	cols := make([]int, n)
	for i := 0; i < len(arr); i++ {
		w := whereAt[arr[i]]
		rows[w.r]++
		cols[w.c]++
		if rows[w.r] == n || cols[w.c] == m {
			return int64(i)
		}
	}
	return -1
}

func main() {
	side := int64(500)
	cells := side * side
	seed := int64(2661)
	flat := shuffled(&seed, cells)
	mat := make([][]int64, side)
	for r := int64(0); r < side; r++ {
		mat[r] = append([]int64(nil), flat[r*side:(r+1)*side]...)
	}
	arr := shuffled(&seed, cells)
	check := int64(0)
	for pass := int64(0); pass < 80; pass++ {
		for k := 0; k < 1000; k++ {
			i := place(&seed, cells)
			j := place(&seed, cells)
			arr[i], arr[j] = arr[j], arr[i]
		}
		answer := firstCompleteIndex(arr, mat)
		check = (check*1009 + answer + pass) % 1000000007
	}
	fmt.Printf("80 passes over a 500 by 500 grid: checksum %d\n", check)
}
