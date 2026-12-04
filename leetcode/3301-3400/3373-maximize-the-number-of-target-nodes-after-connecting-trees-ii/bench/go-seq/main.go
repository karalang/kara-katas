// LeetCode #3373 -- the bench in Go, the ★ arm: each tree split in two by
// the parity of a node's depth, coloured by a breadth-first walk from node
// 0; a node of the first tree has its own colour's count there plus the
// larger of the second tree's two counts.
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

func colours(edges [][]int64) ([]int64, [2]int64) {
	near := adjacency(edges)
	colour := make([]int64, len(near))
	for i := range colour {
		colour[i] = -1
	}
	var counts [2]int64
	colour[0] = 0
	queue := []int64{0}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		counts[colour[u]]++
		for _, v := range near[u] {
			if colour[v] < 0 {
				colour[v] = 1 - colour[u]
				queue = append(queue, v)
			}
		}
	}
	return colour, counts
}

func maxTargetNodes(edges1, edges2 [][]int64) []int64 {
	colour, counts := colours(edges1)
	_, other := colours(edges2)
	best := other[0]
	if other[1] > best {
		best = other[1]
	}
	out := make([]int64, len(colour))
	for u, c := range colour {
		out[u] = counts[c] + best
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomTree(seed *int64, n int64) [][]int64 {
	// two draws a parent, since a draw is less than 32768
	edges := make([][]int64, 0, n-1)
	for i := int64(1); i < n; i++ {
		a := nextRandom(seed)
		b := nextRandom(seed)
		edges = append(edges, []int64{(a*32768 + b) % i, i})
	}
	return edges
}

func main() {
	// two random trees of 10^5 nodes, the constraints' most, drawn once;
	// then 12 rounds, the r-th hanging one node of each tree from a new
	// parent and answering again
	seed := int64(3373)
	n := int64(100000)
	edges1 := randomTree(&seed, n)
	edges2 := randomTree(&seed, n)
	var total, check int64
	for r := int64(0); r < 12; r++ {
		i := 1 + r*7919%(n-1)
		edges1[i-1][0] = nextRandom(&seed) % i
		edges2[i-1][0] = nextRandom(&seed) % i
		for _, a := range maxTargetNodes(edges1, edges2) {
			total += a
			check = (check*31 + a) % 1000000007
		}
	}
	fmt.Printf("12 rounds over 100000 and 100000 nodes: sum %d, checksum %d\n", total, check)
}
