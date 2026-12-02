// LeetCode #1895: Largest Magic Square -- the bench in Go: the same ★
// algorithm and workload as largest_magic_square.kara.
package main

import "fmt"

func table(m, n int) [][]int64 {
	t := make([][]int64, m)
	for i := range t {
		t[i] = make([]int64, n)
	}
	return t
}

func largestMagicSquare(grid [][]int64) int64 {
	m, n := len(grid), len(grid[0])
	row, col := table(m+1, n+1), table(m+1, n+1)
	down, up := table(m+1, n+2), table(m+1, n+2)
	for i := 0; i < m; i++ {
		for j := 0; j < n; j++ {
			v := grid[i][j]
			row[i+1][j+1] = row[i+1][j] + v
			col[i+1][j+1] = col[i][j+1] + v
			down[i+1][j+1] = down[i][j] + v
			up[i+1][j+1] = up[i][j+2] + v
		}
	}
	for k := min(m, n); k > 1; k-- {
		for i := 0; i < m-k+1; i++ {
			for j := 0; j < n-k+1; j++ {
				target := down[i+k][j+k] - down[i][j]
				magic := up[i+k][j+1]-up[i][j+k+1] == target
				for d := 0; d < k && magic; d++ {
					magic = row[i+d+1][j+k]-row[i+d+1][j] == target &&
						col[i+k][j+d+1]-col[i][j+d+1] == target
				}
				if magic {
					return int64(k)
				}
			}
		}
	}
	return 1
}

var seed int64 = 1895

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cases := make([][][]int64, 20)
	for c := range cases {
		cases[c] = table(50, 50)
		for i := range cases[c] {
			for j := range cases[c][i] {
				cases[c][i][j] = 1 + nextRandom()%2
			}
		}
	}
	var check int64
	for call := int64(0); call < 2000; call++ {
		check = (check*31 + largestMagicSquare(cases[(check*7+call)%20])) % 1000000007
	}
	fmt.Printf("2000 calls: checksum %d\n", check)
}
