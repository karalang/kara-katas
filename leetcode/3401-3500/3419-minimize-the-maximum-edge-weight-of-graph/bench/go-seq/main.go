// LeetCode #3419 bench -- Go: the star arm (binary
// search the weight cap, DFS reachability on the
// reversed graph per cap) on 3 graphs from the LCG,
// each n = 20000 with 100000 edges (the constraint
// maximum): a chain i -> i - 1 so the answer always
// exists, plus 80001 random edges. Weights are
// 1 + next % 1000000, so at most 32768 from this
// LCG. Threshold is 1. The checksum folds in each
// answer. Generation is inside the timed region.
package main

import "fmt"

func reachable(rev [][][2]int64, n, cap int64) bool {
	seen := make([]bool, n)
	stack := []int64{0}
	seen[0] = true
	var count int64 = 1
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, e := range rev[u] {
			a, w := e[0], e[1]
			if w <= cap && !seen[a] {
				seen[a] = true
				count++
				stack = append(stack, a)
			}
		}
	}
	return count == n
}

func minMaxWeight(n int64, edges [][3]int64, threshold int64) int64 {
	if n <= 1 {
		return 0
	}
	if threshold == 0 {
		return -1
	}
	rev := make([][][2]int64, n)
	var maxW int64
	for _, e := range edges {
		rev[e[1]] = append(rev[e[1]], [2]int64{e[0], e[2]})
		if e[2] > maxW {
			maxW = e[2]
		}
	}
	if !reachable(rev, n, maxW) {
		return -1
	}
	var lo int64
	hi := maxW
	for lo < hi {
		mid := (lo + hi) / 2
		if reachable(rev, n, mid) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var n int64 = 20000
	var seed int64 = 3419
	var check int64
	for q := 0; q < 3; q++ {
		edges := make([][3]int64, 0, 100000)
		for i := int64(1); i < n; i++ {
			w := 1 + nextRandom(&seed)%1000000
			edges = append(edges, [3]int64{i, i - 1, w})
		}
		for i := 0; i < 80001; i++ {
			a := nextRandom(&seed) % n
			b := nextRandom(&seed) % n
			w := 1 + nextRandom(&seed)%1000000
			edges = append(edges, [3]int64{a, b, w})
		}
		got := minMaxWeight(n, edges, 1)
		check = ((check*131+got)%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("3 queries: checksum %d\n", check)
}
