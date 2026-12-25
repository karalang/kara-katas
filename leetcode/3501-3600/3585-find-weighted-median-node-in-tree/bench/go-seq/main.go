// Bench for LeetCode #3585: the star arm on 5 cases of
// n = 20000 nodes with 20000 queries each,
// generated in the loop from the LCG (seed
// 3585, continuing across cases): node i > 0
// attaches to a uniform earlier node with
// weight uniform in 1..1000000 (a random
// recursive tree, expected depth O(log n)),
// and query endpoints are uniform. Generation
// is inside the timed region for every
// implementation. The sink folds every answer
// as check = (check * 131 + (got + 1) %
// 1000000007) % 1000000007 and prints
// "5 cases: checksum N".

package main

import "fmt"

func weightedMedian(n int64, edges [][3]int64, queries [][2]int64) []int64 {
	adj := make([][][2]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], [2]int64{e[1], e[2]})
		adj[e[1]] = append(adj[e[1]], [2]int64{e[0], e[2]})
	}
	depth := make([]int64, n)
	dist := make([]int64, n)
	up := make([][17]int64, n)
	for i := range depth {
		depth[i] = -1
		for k := range up[i] {
			up[i][k] = -1
		}
	}
	depth[0] = 0
	stack := []int64{0}
	for len(stack) > 0 {
		cur := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, e := range adj[cur] {
			if depth[e[0]] == -1 {
				depth[e[0]] = depth[cur] + 1
				dist[e[0]] = dist[cur] + e[1]
				up[e[0]][0] = cur
				stack = append(stack, e[0])
			}
		}
	}
	for k := 1; k < 17; k++ {
		for v := int64(0); v < n; v++ {
			mid := up[v][k-1]
			if mid != -1 {
				up[v][k] = up[mid][k-1]
			}
		}
	}
	lca := func(a, b int64) int64 {
		if depth[a] < depth[b] {
			a, b = b, a
		}
		diff := depth[a] - depth[b]
		k := 0
		for diff > 0 {
			if diff%2 == 1 {
				a = up[a][k]
			}
			diff /= 2
			k++
		}
		if a == b {
			return a
		}
		for j := 16; j >= 0; j-- {
			if up[a][j] != -1 && up[a][j] != up[b][j] {
				a = up[a][j]
				b = up[b][j]
			}
		}
		return up[a][0]
	}
	ans := make([]int64, 0, len(queries))
	for _, q := range queries {
		u, v := q[0], q[1]
		if u == v {
			ans = append(ans, u)
			continue
		}
		w := lca(u, v)
		total := dist[u] + dist[v] - 2*dist[w]
		need := (total + 1) / 2
		upLen := dist[u] - dist[w]
		if need <= upLen {
			cur := u
			for j := 16; j >= 0; j-- {
				anc := up[cur][j]
				if anc != -1 && dist[u]-dist[anc] < need {
					cur = anc
				}
			}
			ans = append(ans, up[cur][0])
		} else {
			target := dist[w] + (need - upLen)
			cur := v
			for j := 16; j >= 0; j-- {
				anc := up[cur][j]
				if anc != -1 && depth[anc] >= depth[w] && dist[anc] >= target {
					cur = anc
				}
			}
			ans = append(ans, cur)
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3585
	var check int64
	for c := 0; c < 5; c++ {
		edges := make([][3]int64, 0, 19999)
		for i := int64(1); i < 20000; i++ {
			p := nextRandom(&seed) % i
			w := 1 + nextRandom(&seed)%1000000
			edges = append(edges, [3]int64{p, i, w})
		}
		queries := make([][2]int64, 0, 20000)
		for i := 0; i < 20000; i++ {
			u := nextRandom(&seed) % 20000
			v := nextRandom(&seed) % 20000
			queries = append(queries, [2]int64{u, v})
		}
		for _, got := range weightedMedian(20000, edges, queries) {
			check = (check*131 + (got+1)%1000000007) % 1000000007
		}
	}
	fmt.Printf("5 cases: checksum %d\n", check)
}
