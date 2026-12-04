// LeetCode #1489: Find Critical and Pseudo-Critical Edges in Minimum
// Spanning Tree -- the bench in Go, mirroring the ★ arm: Kruskal's weight
// once, then once for each edge left out and once for each edge taken first.
package main

import (
	"fmt"
	"sort"
)

type dsu struct {
	parent []int
	parts  int
}

func newDsu(n int) *dsu {
	d := &dsu{parent: make([]int, n), parts: n}
	for i := range d.parent {
		d.parent[i] = i
	}
	return d
}

func (d *dsu) find(x int) int {
	root := x
	for d.parent[root] != root {
		root = d.parent[root]
	}
	for d.parent[x] != root {
		up := d.parent[x]
		d.parent[x] = root
		x = up
	}
	return root
}

func (d *dsu) union(a, b int) bool {
	ra, rb := d.find(a), d.find(b)
	if ra == rb {
		return false
	}
	d.parent[ra] = rb
	d.parts--
	return true
}

// ok is false when no tree spans
func treeWeight(n int, edges [][3]int32, order []int, skip, force int) (int64, bool) {
	d := newDsu(n)
	var total int64
	if force >= 0 {
		d.union(int(edges[force][0]), int(edges[force][1]))
		total += int64(edges[force][2])
	}
	for _, i := range order {
		if i != skip && d.union(int(edges[i][0]), int(edges[i][1])) {
			total += int64(edges[i][2])
		}
	}
	return total, d.parts == 1
}

func findCriticalAndPseudoCriticalEdges(n int, edges [][3]int32) [][]int32 {
	order := make([]int, len(edges))
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(a, b int) bool { return edges[order[a]][2] < edges[order[b]][2] })
	best, bok := treeWeight(n, edges, order, -1, -1)
	critical, pseudo := []int32{}, []int32{}
	for i := range edges {
		if w, ok := treeWeight(n, edges, order, i, -1); w != best || ok != bok {
			critical = append(critical, int32(i))
		} else if w, ok := treeWeight(n, edges, order, -1, i); w == best && ok == bok {
			pseudo = append(pseudo, int32(i))
		}
	}
	return [][]int32{critical, pseudo}
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1489)
	n := int64(100)
	edges := [][3]int32{}
	joined := map[[2]int64]bool{}
	for v := int64(1); v < n; v++ {
		u := nextRandom(&seed) % v
		joined[[2]int64{u, v}] = true
		edges = append(edges, [3]int32{int32(u), int32(v), int32(1 + nextRandom(&seed)%50)})
	}
	for len(edges) < 200 {
		a := nextRandom(&seed) % n
		b := nextRandom(&seed) % n
		pair := [2]int64{a, b}
		if b < a {
			pair = [2]int64{b, a}
		}
		if a != b && !joined[pair] {
			joined[pair] = true
			edges = append(edges, [3]int32{int32(pair[0]), int32(pair[1]), int32(1 + nextRandom(&seed)%50)})
		}
	}
	var check int64
	for pass := int64(0); pass < 2000; pass++ {
		edges[(check+pass*37)%200][2] = int32(1 + (check+pass)%50)
		ans := findCriticalAndPseudoCriticalEdges(int(n), edges)
		for _, list := range ans {
			check = (check*31 + int64(len(list)) + 1) % 1000000007
			for _, e := range list {
				check = (check*31 + int64(e) + 1) % 1000000007
			}
		}
	}
	fmt.Printf("2000 passes over 200 edges: checksum %d\n", check)
}
