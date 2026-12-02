// LeetCode #1971 bench: five graphs of 2 * 10^5 nodes and 2 * 10^5
// random edges drawn once; then 60 calls of the ★ arm, each on the graph,
// source and destination the checksum so far picks.

package main

import "fmt"

// the root of `x`'s set, every node on the way pointed at it
func find(parent []int64, x int64) int64 {
	root := x
	for parent[root] != root {
		root = parent[root]
	}
	y := x
	for parent[y] != root {
		next := parent[y]
		parent[y] = root
		y = next
	}
	return root
}

func validPath(n int64, edges [][]int64, source, destination int64) bool {
	// every edge joins its ends' sets in a union-find; a path exists when
	// the source and the destination end in one set
	parent := make([]int64, n)
	for i := range parent {
		parent[i] = int64(i)
	}
	for _, e := range edges {
		a := find(parent, e[0])
		b := find(parent, e[1])
		parent[a] = b
	}
	return find(parent, source) == find(parent, destination)
}

var seed int64 = 1971

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const n int64 = 200000
	graphs := make([][][]int64, 5)
	for g := range graphs {
		edges := make([][]int64, 0, 200000)
		for len(edges) < 200000 {
			a := (nextRandom()*32768 + nextRandom()) % n
			b := (nextRandom()*32768 + nextRandom()) % n
			if a != b {
				edges = append(edges, []int64{a, b})
			}
		}
		graphs[g] = edges
	}
	var check int64
	for r := 0; r < 60; r++ {
		s := check % n
		d := (check / 7) % n
		ok := validPath(n, graphs[check%5], s, d)
		if ok {
			check = (check*31 + 7) % 1000000007
		} else {
			check = (check*31 + 3) % 1000000007
		}
	}
	fmt.Printf("60 calls: checksum %d\n", check)
}
