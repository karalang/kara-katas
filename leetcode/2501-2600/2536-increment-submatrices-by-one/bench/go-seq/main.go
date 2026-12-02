// LeetCode #2536 bench, Go: the ★ arm (a difference matrix, then its
// prefix sums) over 20 cases of n = 500 and 10000 queries, 30 passes.
package main

import "fmt"

var seed int64 = 2536

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func rangeAddQueries(n int, queries [][4]int) [][]int64 {
	diff := make([][]int64, n+1)
	for i := range diff {
		diff[i] = make([]int64, n+1)
	}
	for _, q := range queries {
		diff[q[0]][q[1]]++
		diff[q[0]][q[3]+1]--
		diff[q[2]+1][q[1]]--
		diff[q[2]+1][q[3]+1]++
	}
	mat := make([][]int64, n)
	for i := range mat {
		mat[i] = make([]int64, n)
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			var above, left, corner int64
			if i > 0 {
				above = mat[i-1][j]
			}
			if j > 0 {
				left = mat[i][j-1]
			}
			if i > 0 && j > 0 {
				corner = mat[i-1][j-1]
			}
			mat[i][j] = diff[i][j] + above + left - corner
		}
	}
	return mat
}

func main() {
	cases := make([][][4]int, 20)
	for c := range cases {
		queries := make([][4]int, 10000)
		for k := range queries {
			a, b, x, y := int(nextRandom()%500), int(nextRandom()%500), int(nextRandom()%500), int(nextRandom()%500)
			queries[k] = [4]int{min(a, b), min(x, y), max(a, b), max(x, y)}
		}
		cases[c] = queries
	}
	var check int64
	for pass := int64(0); pass < 30; pass++ {
		start := int(check % 20)
		for k := 0; k < 20; k++ {
			mat := rangeAddQueries(500, cases[(start+k)%20])
			var sum int64
			for _, row := range mat {
				for _, v := range row {
					sum = (sum*31 + v) % 1000000007
				}
			}
			check = (check*131 + sum + pass) % 1000000007
		}
	}
	fmt.Printf("30 passes over 20 cases of n = 500 and 10000 queries: checksum %d\n", check)
}
