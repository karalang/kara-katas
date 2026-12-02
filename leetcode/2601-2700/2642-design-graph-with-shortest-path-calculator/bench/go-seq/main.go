// LeetCode #2642: Design Graph With Shortest Path Calculator -- the ★ arm
// in Go, benched: lists of outgoing edges, each question answered by
// Dijkstra's search with a binary heap of (distance, node) pairs, and the
// same workload as graph.kara.
package main

import "fmt"

var seed int64 = 2642

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

type edge struct{ to, cost int64 }
type entry struct{ d, v int64 }

func less(a, b entry) bool { return a.d < b.d || (a.d == b.d && a.v < b.v) }

type heap []entry

func (h *heap) push(e entry) {
	*h = append(*h, e)
	s := *h
	i := len(s) - 1
	for i > 0 && less(e, s[(i-1)/2]) {
		s[i] = s[(i-1)/2]
		i = (i - 1) / 2
	}
	s[i] = e
}

func (h *heap) pop() entry {
	s := *h
	top := s[0]
	last := s[len(s)-1]
	s = s[:len(s)-1]
	i := 0
	for {
		c := 2*i + 1
		if c >= len(s) {
			break
		}
		if c+1 < len(s) && less(s[c+1], s[c]) {
			c++
		}
		if !less(s[c], last) {
			break
		}
		s[i] = s[c]
		i = c
	}
	if len(s) > 0 {
		s[i] = last
	}
	*h = s
	return top
}

type graph struct{ out [][]edge }

func (g *graph) addEdge(u, v, cost int64) { g.out[u] = append(g.out[u], edge{v, cost}) }

func (g *graph) shortestPath(from, to int64) int64 {
	dist := make([]int64, len(g.out))
	for i := range dist {
		dist[i] = -1
	}
	h := heap{}
	h.push(entry{0, from})
	for len(h) > 0 {
		e := h.pop()
		if dist[e.v] >= 0 {
			continue
		}
		dist[e.v] = e.d
		if e.v == to {
			return e.d
		}
		for _, ed := range g.out[e.v] {
			if dist[ed.to] < 0 {
				h.push(entry{e.d + ed.cost, ed.to})
			}
		}
	}
	return -1
}

func main() {
	const n = 100
	var free [][2]int64
	for u := int64(0); u < n; u++ {
		for v := int64(0); v < n; v++ {
			if u != v {
				free = append(free, [2]int64{u, v})
			}
		}
	}
	take := func() [2]int64 {
		i := wide() % int64(len(free))
		p := free[i]
		free[i] = free[len(free)-1]
		free = free[:len(free)-1]
		return p
	}
	g := &graph{out: make([][]edge, n)}
	for k := 0; k < 1000; k++ {
		p := take()
		g.addEdge(p[0], p[1], wide()%1000000+1)
	}
	var check int64
	for q := int64(0); q < 60000; q++ {
		if q%100 == 0 {
			p := take()
			g.addEdge(p[0], p[1], wide()%1000000+1)
		}
		a := nextRandom() % n
		b := nextRandom() % n
		check = (check*31 + g.shortestPath(a, b) + 1 + q) % 1000000007
	}
	fmt.Printf("60000 questions over 100 nodes: checksum %d\n", check)
}
