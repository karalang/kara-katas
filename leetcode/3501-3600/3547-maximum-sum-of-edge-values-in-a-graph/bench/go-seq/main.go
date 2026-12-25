// LeetCode #3547 bench -- Go: the star
// arm (closed form: Q - (2n - 1) on a
// path, Q - (2n - 3) on a cycle, with
// Q = 1^2 + ... + n^2) on 200 connected
// graphs generated in the loop from the
// LCG (seed 3547). Each graph has
// n = 10000 nodes in a single path, or
// a single cycle when its kind draw is
// 0 mod 3, with the node order along
// the path or cycle relabelled by a
// Fisher-Yates shuffle driven by the
// same LCG. Generation is inside the
// timed region; the arm itself reads
// only n and the edge count. The
// checksum folds in every answer as
// check = (check * 131 + got + 1) %
// 1000000007.

package main

import "fmt"

func maxScore(n int64,
	edges [][2]int64) int64 {
	if n <= 1 {
		return 0
	}
	q := n * (n + 1) * (2*n + 1) / 6
	if int64(len(edges)) == n {
		return q - (2*n - 3)
	}
	return q - (2*n - 1)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var n int64 = 10000
	var seed int64 = 3547
	var check int64
	for c := 0; c < 200; c++ {
		kind := nextRandom(&seed) % 3
		perm := make([]int64, n)
		for i := int64(0); i < n; i++ {
			perm[i] = i
		}
		for i := n - 1; i >= 1; i-- {
			j := nextRandom(&seed) % (i + 1)
			perm[i], perm[j] = perm[j], perm[i]
		}
		var edges [][2]int64
		for k := int64(0); k < n-1; k++ {
			edges = append(edges,
				[2]int64{perm[k], perm[k+1]})
		}
		if kind == 0 {
			edges = append(edges,
				[2]int64{perm[n-1], perm[0]})
		}
		got := maxScore(n, edges)
		check = (check*131 + got + 1) %
			1000000007
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
