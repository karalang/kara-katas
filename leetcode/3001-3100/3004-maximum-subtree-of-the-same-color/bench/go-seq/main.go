// LeetCode #3004: Maximum Subtree of the Same Color -- the bench twin of
// subtree.kara: an explicit stack orders every node before its
// children, and the order walked back settles each node's size and
// whether its subtree is one color.
package main

import "fmt"

func maximumSubtreeSize(edges [][2]int64, colors []int64) int64 {
	n := len(colors)
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	parent := make([]int64, n)
	for v := range parent {
		parent[v] = -1
	}
	order := make([]int64, 0, n)
	stack := []int64{0}
	seen := make([]bool, n)
	seen[0] = true
	for len(stack) > 0 {
		v := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		order = append(order, v)
		for _, u := range adj[v] {
			if !seen[u] {
				seen[u] = true
				parent[u] = v
				stack = append(stack, u)
			}
		}
	}
	size := make([]int64, n)
	uniform := make([]bool, n)
	for v := range size {
		size[v] = 1
		uniform[v] = true
	}
	best := int64(0)
	for i := len(order) - 1; i >= 0; i-- {
		v := order[i]
		if uniform[v] && size[v] > best {
			best = size[v]
		}
		p := parent[v]
		if p >= 0 {
			size[p] += size[v]
			if !uniform[v] || colors[v] != colors[p] {
				uniform[p] = false
			}
		}
	}
	return best
}

var seed int64 = 3004

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n, rounds := 20, int64(50000), int64(10)
	type tree struct {
		edges  [][2]int64
		colors []int64
	}
	trees := make([]tree, 0, count)
	for t := 0; t < count; t++ {
		edges := make([][2]int64, 0, n-1)
		for i := int64(1); i < n; i++ {
			edges = append(edges, [2]int64{nextRandom() % i, i})
		}
		for i := int64(len(edges) - 1); i >= 1; i-- {
			j := nextRandom() % (i + 1)
			edges[i], edges[j] = edges[j], edges[i]
		}
		palette := 1 + nextRandom()%3
		colors := make([]int64, n)
		for v := range colors {
			colors[v] = 1 + nextRandom()%palette
		}
		trees = append(trees, tree{edges, colors})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, t := range trees {
			check = (check*31 + maximumSubtreeSize(t.edges, t.colors) + round) % 1000000007
		}
	}
	fmt.Printf("%d trees of %d nodes, %d rounds: checksum %d\n", count, n, rounds, check)
}
