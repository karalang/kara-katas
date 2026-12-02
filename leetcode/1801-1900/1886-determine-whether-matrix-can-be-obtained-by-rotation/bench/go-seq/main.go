// LeetCode #1886: Determine Whether Matrix Can Be Obtained By Rotation -- the
// bench in Go: the same ★ algorithm and workload as find_rotation.kara.
package main

import "fmt"

func findRotation(mat, target [][]int64) bool {
	n := len(mat)
	turns := [4]bool{true, true, true, true}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			v := mat[i][j]
			if target[i][j] != v {
				turns[0] = false
			}
			if target[j][n-1-i] != v {
				turns[1] = false
			}
			if target[n-1-i][n-1-j] != v {
				turns[2] = false
			}
			if target[n-1-j][i] != v {
				turns[3] = false
			}
		}
	}
	return turns[0] || turns[1] || turns[2] || turns[3]
}

var seed int64 = 1886

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	n := 10
	mats := make([][][]int64, 0, 1000)
	targets := make([][][]int64, 0, 1000)
	for c := 0; c < 1000; c++ {
		mat := make([][]int64, n)
		for i := range mat {
			mat[i] = make([]int64, n)
			for j := range mat[i] {
				mat[i][j] = nextRandom() % 2
			}
		}
		target := make([][]int64, n)
		for i := range target {
			target[i] = append([]int64(nil), mat[i]...)
		}
		k := nextRandom() % 4
		for q := int64(0); q < k; q++ {
			r := make([][]int64, n)
			for i := range r {
				r[i] = make([]int64, n)
			}
			for i := 0; i < n; i++ {
				for j := 0; j < n; j++ {
					r[j][n-1-i] = target[i][j]
				}
			}
			target = r
		}
		if nextRandom()%2 == 0 {
			cell := int(nextRandom() % int64(n*n))
			target[cell/n][cell%n] = 1 - target[cell/n][cell%n]
		}
		mats = append(mats, mat)
		targets = append(targets, target)
	}
	var check int64
	for call := int64(0); call < 1000000; call++ {
		c := (check*7 + call) % 1000
		v := int64(1)
		if findRotation(mats[c], targets[c]) {
			v = 2
		}
		check = (check*31 + v) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
