// LeetCode #3553 bench -- Go: the
// star arm (binary-lifting LCA plus
// root distances, answer half the sum
// of the three pairwise distances) on
// 40 recursive trees of n = 10000
// nodes with 10000 queries each,
// generated in the loop from the LCG
// (seed 3553): node i attaches to a
// drawn earlier node with a drawn
// weight (1 + draw % 100000), then
// each query draws three terminals.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 +
// got + 1) % 1000000007.

package main

import "fmt"

func lca(up [][]int64, depth []int64,
	a, b int64) int64 {
	if depth[a] < depth[b] {
		a, b = b, a
	}
	diff := depth[a] - depth[b]
	var k int64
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
	for k = int64(len(up)) - 1; k >= 0; k-- {
		if up[k][a] != up[k][b] {
			a = up[k][a]
			b = up[k][b]
		}
	}
	return up[0][a]
}

func treeDist(up [][]int64, depth []int64,
	dist []int64, a, b int64) int64 {
	w := lca(up, depth, a, b)
	return dist[a] + dist[b] - 2*dist[w]
}

func minimumWeight(edges [][3]int64,
	queries [][3]int64) []int64 {
	n := len(edges) + 1
	type adjEntry struct {
		to int64
		w  int64
	}
	adj := make([][]adjEntry, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]],
			adjEntry{e[1], e[2]})
		adj[e[1]] = append(adj[e[1]],
			adjEntry{e[0], e[2]})
	}
	levels := 17
	up := make([][]int64, levels)
	for k := range up {
		up[k] = make([]int64, n)
	}
	depth := make([]int64, n)
	dist := make([]int64, n)
	seen := make([]bool, n)
	seen[0] = true
	type frame struct {
		u int64
		p int64
	}
	stack := []frame{{0, 0}}
	for len(stack) > 0 {
		f := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		up[0][f.u] = f.p
		for _, e := range adj[f.u] {
			if !seen[e.to] {
				seen[e.to] = true
				depth[e.to] = depth[f.u] + 1
				dist[e.to] = dist[f.u] + e.w
				stack = append(stack,
					frame{e.to, f.u})
			}
		}
	}
	for k := 1; k < levels; k++ {
		for v := 0; v < n; v++ {
			up[k][v] = up[k-1][up[k-1][v]]
		}
	}
	ans := make([]int64, 0, len(queries))
	for _, q := range queries {
		total := treeDist(up, depth, dist,
			q[0], q[1]) +
			treeDist(up, depth, dist,
				q[1], q[2]) +
			treeDist(up, depth, dist,
				q[0], q[2])
		ans = append(ans, total/2)
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var n int64 = 10000
	var seed int64 = 3553
	var check int64
	for c := 0; c < 40; c++ {
		edges := make([][3]int64, 0, n-1)
		for i := int64(1); i < n; i++ {
			p := nextRandom(&seed) % i
			w := 1 + nextRandom(&seed)%100000
			edges = append(edges,
				[3]int64{p, i, w})
		}
		queries := make([][3]int64, 0, 10000)
		for q := 0; q < 10000; q++ {
			a := nextRandom(&seed) % n
			b := nextRandom(&seed) % n
			cc := nextRandom(&seed) % n
			queries = append(queries,
				[3]int64{a, b, cc})
		}
		ans := minimumWeight(edges, queries)
		for _, v := range ans {
			check = (check*131 + v + 1) %
				1000000007
		}
	}
	fmt.Printf("40 cases: checksum %d\n", check)
}
