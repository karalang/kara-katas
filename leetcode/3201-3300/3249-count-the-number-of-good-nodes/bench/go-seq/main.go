// LeetCode #3249 -- the tree is walked from node 0 in breadth-first
// order, keeping each node's parent; read back to front, that order
// has every child before its parent, so subtree sizes add up in one
// pass. A node is good when all its children's subtrees have the same
// size: each node keeps the size of its first child seen, and a child
// of another size marks the parent bad. O(n)
package main

import "fmt"

var seed int64 = 3249

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func countGoodNodes(edges [][]int64) int64 {
	n := len(edges) + 1
	adjacent := make([][]int64, n)
	for _, e := range edges {
		adjacent[e[0]] = append(adjacent[e[0]], e[1])
		adjacent[e[1]] = append(adjacent[e[1]], e[0])
	}
	parent := make([]int64, n)
	for u := range parent {
		parent[u] = -1
	}
	order := []int64{0}
	for head := 0; head < len(order); head++ {
		u := order[head]
		for _, v := range adjacent[u] {
			if v != parent[u] {
				parent[v] = u
				order = append(order, v)
			}
		}
	}
	size := make([]int64, n)
	// the size of each node's first child seen, 0 for none yet
	first := make([]int64, n)
	good := make([]bool, n)
	for u := range size {
		size[u] = 1
		good[u] = true
	}
	for k := len(order) - 1; k >= 0; k-- {
		u := order[k]
		p := parent[u]
		if p >= 0 {
			size[p] += size[u]
			if first[p] == 0 {
				first[p] = size[u]
			} else if first[p] != size[u] {
				good[p] = false
			}
		}
	}
	count := int64(0)
	for _, g := range good {
		if g {
			count++
		}
	}
	return count
}

func randomTree(n int64) [][]int64 {
	// each node from 1 on hangs from a random earlier one; each edge
	// written either way round, and the edges shuffled
	edges := make([][]int64, 0, n-1)
	for i := int64(1); i < n; i++ {
		p := nextRandom() % i
		if nextRandom()%2 == 0 {
			edges = append(edges, []int64{p, i})
		} else {
			edges = append(edges, []int64{i, p})
		}
	}
	for i := len(edges) - 1; i >= 1; i-- {
		j := nextRandom() % int64(i+1)
		edges[i], edges[j] = edges[j], edges[i]
	}
	return edges
}

func main() {
	// 12 random trees of 100000 nodes, the constraints' most, each node
	// hung from a random earlier one, all drawn before any is counted
	trees := make([][][]int64, 12)
	for t := range trees {
		trees[t] = randomTree(100000)
	}
	total, check := int64(0), int64(0)
	for _, edges := range trees {
		good := countGoodNodes(edges)
		total += good
		check = (check*31 + good) % 1000000007
	}
	fmt.Printf("12 random trees of 100000 nodes: good sum %d, checksum %d\n", total, check)
}
