// LeetCode #3372 -- the bench in Go, the ★ arm: a breadth-first walk from
// every node of each tree counts the nodes within reach; a node of the
// first tree, joined by one new edge to the best node of the second, gains
// that node's count within k - 1, the same for every node of the first tree.
package main

import "fmt"

func adjacency(edges [][]int64) [][]int64 {
	near := make([][]int64, len(edges)+1)
	for _, e := range edges {
		near[e[0]] = append(near[e[0]], e[1])
		near[e[1]] = append(near[e[1]], e[0])
	}
	return near
}

func within(near [][]int64, start, reach int64) int64 {
	if reach < 0 {
		return 0
	}
	dist := make([]int64, len(near))
	for i := range dist {
		dist[i] = -1
	}
	dist[start] = 0
	queue := []int64{start}
	head := 0
	for head < len(queue) {
		u := queue[head]
		head++
		if dist[u] == reach {
			continue
		}
		for _, v := range near[u] {
			if dist[v] < 0 {
				dist[v] = dist[u] + 1
				queue = append(queue, v)
			}
		}
	}
	return int64(len(queue))
}

func maxTargetNodes(edges1, edges2 [][]int64, k int64) []int64 {
	first := adjacency(edges1)
	second := adjacency(edges2)
	var best int64
	for v := range second {
		c := within(second, int64(v), k-1)
		if v == 0 || c > best {
			best = c
		}
	}
	out := make([]int64, len(first))
	for u := range first {
		out[u] = within(first, int64(u), k) + best
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// two random trees of 1000 nodes, the constraints' most, drawn once;
	// then 20 rounds, the r-th answering with k = 2 + r
	seed := int64(3372)
	n := int64(1000)
	edges1 := make([][]int64, 0, n-1)
	for i := int64(1); i < n; i++ {
		edges1 = append(edges1, []int64{nextRandom(&seed) % i, i})
	}
	edges2 := make([][]int64, 0, n-1)
	for i := int64(1); i < n; i++ {
		edges2 = append(edges2, []int64{nextRandom(&seed) % i, i})
	}
	var total, check int64
	for r := int64(0); r < 20; r++ {
		for _, a := range maxTargetNodes(edges1, edges2, 2+r) {
			total += a
			check = (check*31 + a) % 1000000007
		}
	}
	fmt.Printf("20 rounds over 1000 and 1000 nodes: sum %d, checksum %d\n", total, check)
}
