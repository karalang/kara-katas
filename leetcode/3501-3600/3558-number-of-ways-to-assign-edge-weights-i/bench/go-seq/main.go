// LeetCode #3558 bench -- Go: the
// star arm (adjacency list, breadth-
// first levels from the root 1,
// answer 2^(d-1) modulo 1000000007 by
// binary exponentiation for the
// deepest depth d) on 20 trees of
// 20000 nodes generated in the loop
// from the LCG (seed 3558), each node
// i > 1 attached to a uniform earlier
// node. Generation is inside the
// timed region. The checksum folds in
// every answer as check = (check *
// 131 + got + 1) % 1000000007.

package main

import "fmt"

func powMod(base int64, exp int64) int64 {
	var result int64 = 1
	b := base % 1000000007
	e := exp
	for e > 0 {
		if e%2 == 1 {
			result = result * b % 1000000007
		}
		b = b * b % 1000000007
		e /= 2
	}
	return result
}

func assignEdgeWeights(edges [][]int64) int64 {
	if len(edges) == 0 {
		return 0
	}
	n := int64(len(edges)) + 1
	adj := make([][]int64, n+1)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	depth := make([]int64, n+1)
	for i := range depth {
		depth[i] = -1
	}
	depth[1] = 0
	frontier := []int64{1}
	var d int64
	for len(frontier) > 0 {
		var next []int64
		for _, u := range frontier {
			for _, v := range adj[u] {
				if depth[v] == -1 {
					depth[v] = d + 1
					next = append(next, v)
				}
			}
		}
		if len(next) > 0 {
			d++
		}
		frontier = next
	}
	return powMod(2, d-1)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3558
	var check int64
	for c := 0; c < 20; c++ {
		var edges [][]int64
		for i := int64(2); i <= 20000; i++ {
			parent := 1 + nextRandom(&seed)%(i-1)
			edges = append(edges,
				[]int64{parent, i})
		}
		got := assignEdgeWeights(edges)
		check = (check*131 + got + 1) %
			1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
