// LeetCode #2699: Modify Graph Edge Weights -- the ★ arm in Go, benched:
// every -1 edge first at 2 * 10^9, then set to 1 one at a time until the
// shortest path reaches the target, the same workload as weights.kara.
package main

import (
	"container/heap"
	"fmt"
)

const big int64 = 2000000000

type item struct{ d, v int64 }
type pq []item

func (h pq) Len() int { return len(h) }
func (h pq) Less(i, j int) bool {
	return h[i].d < h[j].d || (h[i].d == h[j].d && h[i].v < h[j].v)
}
func (h pq) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *pq) Push(x interface{}) { *h = append(*h, x.(item)) }
func (h *pq) Pop() interface{} {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

type arc struct{ u, w int64 }

func shortest(n int64, edges [][]int64, source, destination int64) int64 {
	adj := make([][]arc, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], arc{e[1], e[2]})
		adj[e[1]] = append(adj[e[1]], arc{e[0], e[2]})
	}
	dist := make([]int64, n)
	for i := range dist {
		dist[i] = big * 1000
	}
	dist[source] = 0
	h := &pq{{0, source}}
	for h.Len() > 0 {
		it := heap.Pop(h).(item)
		if it.d > dist[it.v] {
			continue
		}
		for _, a := range adj[it.v] {
			if it.d+a.w < dist[a.u] {
				dist[a.u] = it.d + a.w
				heap.Push(h, item{it.d + a.w, a.u})
			}
		}
	}
	return dist[destination]
}

func modifiedGraphEdges(n int64, edges [][]int64, source, destination, target int64) [][]int64 {
	out := make([][]int64, len(edges))
	for i, e := range edges {
		w := e[2]
		if w == -1 {
			w = big
		}
		out[i] = []int64{e[0], e[1], w}
	}
	d := shortest(n, out, source, destination)
	if d < target {
		return nil
	}
	if d == target {
		return out
	}
	for k := range edges {
		if edges[k][2] != -1 {
			continue
		}
		out[k][2] = 1
		d := shortest(n, out, source, destination)
		if d <= target {
			out[k][2] += target - d
			return out
		}
	}
	return nil
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	n := int64(150)
	seed := int64(2699)
	used := make([]bool, n*n)
	var edges [][]int64
	for i := 0; i < 600; i++ {
		a := place(&seed, n)
		b := place(&seed, n)
		if a == b || used[a*n+b] {
			continue
		}
		used[a*n+b] = true
		used[b*n+a] = true
		var w int64
		if place(&seed, 6) == 0 {
			w = -1
		} else {
			w = 1 + place(&seed, 1000)
		}
		edges = append(edges, []int64{a, b, w})
	}
	check := int64(0)
	for p := int64(0); p < 1000; p++ {
		source := place(&seed, n)
		destination := (source + 1 + place(&seed, n-1)) % n
		target := 1 + place(&seed, 800)
		out := modifiedGraphEdges(n, edges, source, destination, target)
		s := int64(len(out))
		for _, e := range out {
			s += e[2]
		}
		check = (check*1009 + s%1000000007 + p) % 1000000007
	}
	fmt.Printf("1000 passes over %d edges: checksum %d\n", len(edges), check)
}
