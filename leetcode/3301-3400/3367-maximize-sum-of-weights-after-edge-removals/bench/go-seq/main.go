// LeetCode #3367 -- the bench in Go, the ★ arm: the tree rooted at 0 and
// walked in an order from a stack; then in reverse, each node's two bests
// from its children's gains, sorted, the largest above 0 taken.
package main

import (
	"fmt"
	"sort"
)

type link struct{ to, w int64 }

func maximizeSumOfWeights(edges [][3]int64, k int) int64 {
	n := len(edges) + 1
	near := make([][]link, n)
	for _, e := range edges {
		near[e[0]] = append(near[e[0]], link{e[1], e[2]})
		near[e[1]] = append(near[e[1]], link{e[0], e[2]})
	}
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = -1
	}
	up := make([]int64, n)
	seen := make([]bool, n)
	seen[0] = true
	order := []int64{}
	stack := []int64{0}
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		order = append(order, u)
		for _, l := range near[u] {
			if !seen[l.to] {
				seen[l.to] = true
				parent[l.to] = u
				up[l.to] = l.w
				stack = append(stack, l.to)
			}
		}
	}
	free := make([]int64, n)
	held := make([]int64, n)
	base := make([]int64, n)
	gains := make([][]int64, n)
	sum := func(g []int64, take int) int64 {
		var s int64
		for i := 0; i < take && i < len(g); i++ {
			if g[i] > 0 {
				s += g[i]
			}
		}
		return s
	}
	for i := len(order) - 1; i >= 0; i-- {
		u := order[i]
		g := append([]int64(nil), gains[u]...)
		sort.Slice(g, func(a, b int) bool { return g[a] > g[b] })
		free[u] = base[u] + sum(g, k)
		held[u] = base[u] + sum(g, k-1)
		if p := parent[u]; p >= 0 {
			base[p] += free[u]
			gains[p] = append(gains[p], up[u]+held[u]-free[u])
		}
	}
	return free[0]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// a random tree of 10^5 nodes, the constraints' most, weights up to
	// 10^6, drawn once; then 10 rounds, the r-th setting one edge's
	// weight and answering with k = 1 + r % 5
	seed := int64(3367)
	const n = 100000
	edges := make([][3]int64, n-1)
	for i := int64(1); i < n; i++ {
		p := nextRandom(&seed) % i
		hi := nextRandom(&seed)
		lo := nextRandom(&seed)
		edges[i-1] = [3]int64{p, i, 1 + (hi*32768+lo)%1000000}
	}
	var total, check int64
	for r := int64(0); r < 10; r++ {
		edges[r*7919%(n-1)][2] = 1 + r*104729%1000000
		got := maximizeSumOfWeights(edges, int(1+r%5))
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("10 rounds over 100000 nodes: sum %d, checksum %d\n", total, check)
}
