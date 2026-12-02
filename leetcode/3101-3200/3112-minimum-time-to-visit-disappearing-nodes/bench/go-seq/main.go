// LeetCode #3112 bench -- the ★ arm: Dijkstra with a smallest-first
// heap of (time, node), an arrival kept only while it is earlier than
// the node's deadline.
package main

import (
	"container/heap"
	"fmt"
)

type entry struct {
	t int64
	u int
}

type minHeap []entry

func (h minHeap) Len() int { return len(h) }
func (h minHeap) Less(i, j int) bool {
	return h[i].t < h[j].t || (h[i].t == h[j].t && h[i].u < h[j].u)
}
func (h minHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x interface{}) { *h = append(*h, x.(entry)) }
func (h *minHeap) Pop() interface{} {
	old := *h
	e := old[len(old)-1]
	*h = old[:len(old)-1]
	return e
}

type arc struct {
	v      int
	length int64
}

func minimumTime(n int, edges [][3]int64, disappear []int64) []int64 {
	adjacent := make([][]arc, n)
	for _, e := range edges {
		adjacent[e[0]] = append(adjacent[e[0]], arc{int(e[1]), e[2]})
		adjacent[e[1]] = append(adjacent[e[1]], arc{int(e[0]), e[2]})
	}
	time := make([]int64, n)
	for i := range time {
		time[i] = -1
	}
	time[0] = 0
	queue := &minHeap{{0, 0}}
	for queue.Len() > 0 {
		e := heap.Pop(queue).(entry)
		if e.t > time[e.u] {
			continue
		}
		for _, a := range adjacent[e.u] {
			arrive := e.t + a.length
			if arrive < disappear[a.v] && (time[a.v] == -1 || arrive < time[a.v]) {
				time[a.v] = arrive
				heap.Push(queue, entry{arrive, a.v})
			}
		}
	}
	return time
}

var seed int64 = 3112

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n, m := 4, 100000, 200000
	type graph struct {
		edges     [][3]int64
		disappear []int64
	}
	cases := make([]graph, 0, count)
	for c := 0; c < count; c++ {
		edges := make([][3]int64, m)
		for i := range edges {
			a := nextRandom()
			b := nextRandom()
			u := (a*32768 + b) % int64(n)
			x := nextRandom()
			y := nextRandom()
			v := (x*32768 + y) % int64(n)
			edges[i] = [3]int64{u, v, 1 + nextRandom()%1000}
		}
		disappear := make([]int64, n)
		for i := range disappear {
			disappear[i] = 1 + nextRandom()%10000
		}
		cases = append(cases, graph{edges, disappear})
	}
	check := int64(0)
	for _, g := range cases {
		for _, t := range minimumTime(n, g.edges, g.disappear) {
			check = (check*31 + t + 1) % 1000000007
		}
	}
	fmt.Printf("%d graphs of %d nodes and %d edges: checksum %d\n", count, n, m, check)
}
