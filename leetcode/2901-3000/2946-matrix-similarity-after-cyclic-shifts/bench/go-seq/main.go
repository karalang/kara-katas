// LeetCode #2946: Matrix Similarity After Cyclic Shifts -- Go mirror of
// shift.kara (★): every cell compared with the cell `k` along from it.
package main

import "fmt"

func areSimilar(mat [][]int64, k int64) bool {
	for _, row := range mat {
		n := int64(len(row))
		for j := int64(0); j < n; j++ {
			if row[j] != row[(j+k)%n] {
				return false
			}
		}
	}
	return true
}

var seed int64 = 2946

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 10000, 10
	type grid struct {
		mat [][]int64
		k   int64
	}
	cases := make([]grid, 0, count)
	for c := 0; c < count; c++ {
		mat := make([][]int64, 25)
		for i := range mat {
			var base [5]int64
			for b := range base {
				base[b] = 1 + nextRandom()%25
			}
			mat[i] = make([]int64, 25)
			for j := range mat[i] {
				mat[i][j] = base[j%5]
			}
		}
		var k int64
		if nextRandom()%4 == 0 {
			k = 1 + nextRandom()%50
		} else {
			k = 5 * (1 + nextRandom()%10)
		}
		cases = append(cases, grid{mat, k})
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, g := range cases {
			same := int64(0)
			if areSimilar(g.mat, g.k) {
				same = 1
			}
			check = (check*31 + same + round) % 1000000007
		}
	}
	fmt.Printf("%d matrices of 25 x 25, %d rounds: checksum %d\n", count, rounds, check)
}
