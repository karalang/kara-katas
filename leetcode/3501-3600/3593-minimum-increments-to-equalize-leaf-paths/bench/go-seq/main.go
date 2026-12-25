// Bench for LeetCode #3593: the star arm on
// 3 cases of n = 100000 (the constraint
// ceiling), random recursive trees generated
// in the loop. For case c an LCG seeded
// 3593 + c * 1000003 (seed = (seed *
// 1103515245 + 12345) % 2147483648, output
// seed / 65536) draws node 0's cost uniform
// in 1..10^9, then for each node i >= 1 a
// parent uniform below i and a cost uniform
// in 1..10^9. Generation is inside the
// timed region for every implementation.
// The sink folds every answer as check =
// (check * 131 + ans + 1) % 1000000007 and
// prints "3 cases: checksum N".

package main

import "fmt"

func minIncrease(n int64, edges [][]int64, cost []int64) int64 {
	if n <= 1 {
		return 0
	}
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = -1
	}
	order := []int64{0}
	for idx := 0; idx < len(order); idx++ {
		u := order[idx]
		for _, v := range adj[u] {
			if v != parent[u] {
				parent[v] = u
				order = append(order, v)
			}
		}
	}
	down := make([]int64, n)
	var ans int64
	for pos := len(order) - 1; pos >= 0; pos-- {
		u := order[pos]
		var best int64
		for _, v := range adj[u] {
			if parent[v] == u && down[v] > best {
				best = down[v]
			}
		}
		for _, v := range adj[u] {
			if parent[v] == u && down[v] < best {
				ans++
			}
		}
		down[u] = cost[u] + best
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var check int64
	for c := int64(0); c < 3; c++ {
		seed := 3593 + c*1000003
		edges := [][]int64{}
		cost := []int64{1 + nextRandom(&seed) % 1000000000}
		for i := int64(1); i < 100000; i++ {
			parent := nextRandom(&seed) % i
			edges = append(edges, []int64{parent, i})
			cost = append(cost, 1+nextRandom(&seed)%1000000000)
		}
		ans := minIncrease(100000, edges, cost)
		check = (check*131 + ans + 1) % 1000000007
	}
	fmt.Printf("3 cases: checksum %d\n", check)
}
