// LeetCode #2643: Row With Maximum Ones -- the ★ arm in Go, benched: each
// row's ones counted by summing it, a row kept only when its count is
// strictly larger, and the same workload as ones.kara.
package main

import "fmt"

var seed int64 = 2643

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func rowAndMaximumOnes(mat [][]int64) []int64 {
	bestRow, best := int64(0), int64(-1)
	for i, row := range mat {
		var ones int64
		for _, x := range row {
			ones += x
		}
		if ones > best {
			bestRow, best = int64(i), ones
		}
	}
	return []int64{bestRow, best}
}

func main() {
	const n = 300
	mat := make([][]int64, n)
	for i := range mat {
		mat[i] = make([]int64, n)
		for j := range mat[i] {
			mat[i][j] = nextRandom() % 2
		}
	}
	var check int64
	for pass := int64(0); pass < 15000; pass++ {
		for k := 0; k < 100; k++ {
			i := nextRandom() % n
			j := nextRandom() % n
			mat[i][j] = 1 - mat[i][j]
		}
		a := rowAndMaximumOnes(mat)
		check = (check*1009 + a[0]*401 + a[1] + pass) % 1000000007
	}
	fmt.Printf("15000 passes over a 300 by 300 grid: checksum %d\n", check)
}
