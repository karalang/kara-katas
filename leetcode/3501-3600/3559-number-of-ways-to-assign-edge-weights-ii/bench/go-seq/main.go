// LeetCode #3559 bench -- Go: the star
// arm (binary-lifting LCA plus
// precomputed powers of two) on 10
// recursive trees of n = 20000 nodes
// with 20000 queries each, generated
// in the loop from the LCG (seed
// 3559): node i attaches to a drawn
// earlier node, then each query draws
// two nodes. Generation is inside the
// timed region. The checksum folds in
// every answer as check = (check * 131
// + got + 1) % 1000000007.

package main

import "fmt"

func lca(up [][]int64, depth []int64,
	a, b int64) int64 {
	if depth[a] < depth[b] {
		a, b = b, a
	}
	diff := depth[a] - depth[b]
	k := 0
	for diff > 0 {
		if diff%2 == 1 {
			a = up[k][a]
		}
		diff /= 2
		k++
	}
	if a == b {
		return a
	}
	for k := len(up) - 1; k >= 0; k-- {
		if up[k][a] != up[k][b] {
			a = up[k][a]
			b = up[k][b]
		}
	}
	return up[0][a]
}

func assignEdgeWeights(edges, queries [][2]int64) []int64 {
	n := int64(len(edges) + 1)
	adj := make([][]int64, n+1)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	levels := 17
	up := make([][]int64, levels)
	for k := range up {
		up[k] = make([]int64, n+1)
		for v := range up[k] {
			up[k][v] = 1
		}
	}
	depth := make([]int64, n+1)
	seen := make([]bool, n+1)
	seen[1] = true
	stack := []int64{1}
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, v := range adj[u] {
			if !seen[v] {
				seen[v] = true
				depth[v] = depth[u] + 1
				up[0][v] = u
				stack = append(stack, v)
			}
		}
	}
	for k := 1; k < levels; k++ {
		for v := int64(1); v <= n; v++ {
			up[k][v] = up[k-1][up[k-1][v]]
		}
	}
	pow2 := make([]int64, n+1)
	pow2[0] = 1
	for i := int64(1); i <= n; i++ {
		pow2[i] = pow2[i-1] * 2 % 1000000007
	}
	ans := make([]int64, 0, len(queries))
	for _, q := range queries {
		w := lca(up, depth, q[0], q[1])
		dist := depth[q[0]] + depth[q[1]] -
			2*depth[w]
		if dist == 0 {
			ans = append(ans, 0)
		} else {
			ans = append(ans, pow2[dist-1])
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	n := int64(20000)
	var seed int64 = 3559
	var check int64
	for c := 0; c < 10; c++ {
		edges := make([][2]int64, 0, n-1)
		for i := int64(2); i <= n; i++ {
			p := 1 + nextRandom(&seed)%(i-1)
			edges = append(edges, [2]int64{p, i})
		}
		queries := make([][2]int64, 0, 20000)
		for q := 0; q < 20000; q++ {
			a := 1 + nextRandom(&seed)%n
			b := 1 + nextRandom(&seed)%n
			queries = append(queries,
				[2]int64{a, b})
		}
		for _, v := range assignEdgeWeights(
			edges, queries) {
			check = (check*131 + v + 1) %
				1000000007
		}
	}
	fmt.Printf("10 cases: checksum %d\n", check)
}
