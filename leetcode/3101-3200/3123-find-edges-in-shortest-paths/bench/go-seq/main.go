// LeetCode #3123 bench -- the ★ arm: Dijkstra from node 0 and from node
// n - 1 with a smallest-first heap of (distance, node); an edge is on a
// shortest path when one end's distance, its weight and the other end's
// distance from n - 1 add up to the shortest.
package main

import (
	"container/heap"
	"fmt"
	"math"
)

type item struct{ d, u int64 }
type queue []item

func (q queue) Len() int { return len(q) }
func (q queue) Less(i, j int) bool {
	return q[i].d < q[j].d || (q[i].d == q[j].d && q[i].u < q[j].u)
}
func (q queue) Swap(i, j int) { q[i], q[j] = q[j], q[i] }
func (q *queue) Push(x any)   { *q = append(*q, x.(item)) }
func (q *queue) Pop() any {
	old := *q
	x := old[len(old)-1]
	*q = old[:len(old)-1]
	return x
}

type arc struct{ v, w int64 }

func distances(n int64, around [][]arc, from int64) []int64 {
	dist := make([]int64, n)
	for i := range dist {
		dist[i] = math.MaxInt64
	}
	q := &queue{}
	dist[from] = 0
	heap.Push(q, item{0, from})
	for q.Len() > 0 {
		it := heap.Pop(q).(item)
		if it.d > dist[it.u] {
			continue
		}
		for _, a := range around[it.u] {
			if it.d+a.w < dist[a.v] {
				dist[a.v] = it.d + a.w
				heap.Push(q, item{it.d + a.w, a.v})
			}
		}
	}
	return dist
}

func findAnswer(n int64, edges [][3]int64) []bool {
	around := make([][]arc, n)
	for _, e := range edges {
		around[e[0]] = append(around[e[0]], arc{e[1], e[2]})
		around[e[1]] = append(around[e[1]], arc{e[0], e[2]})
	}
	start := distances(n, around, 0)
	end := distances(n, around, n-1)
	shortest := start[n-1]
	on := make([]bool, len(edges))
	for i, e := range edges {
		a, b, w := e[0], e[1], e[2]
		through := func(x, y int64) bool {
			return start[x] != math.MaxInt64 && end[y] != math.MaxInt64 && start[x]+w+end[y] == shortest
		}
		on[i] = shortest != math.MaxInt64 && (through(a, b) || through(b, a))
	}
	return on
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count, n, m := int64(6), int64(30000), 150000
	seed := int64(3123)
	graphs := make([][][3]int64, count)
	for g := range graphs {
		edges := make([][3]int64, 0, m)
		for len(edges) < m {
			a := nextRandom(&seed) % n
			b := nextRandom(&seed) % n
			if a != b {
				edges = append(edges, [3]int64{a, b, 1 + nextRandom(&seed)%4})
			}
		}
		graphs[g] = edges
	}
	check := int64(0)
	for _, edges := range graphs {
		on := findAnswer(n, edges)
		for i, x := range on {
			if x {
				check = (check*31 + int64(i) + 1) % 1000000007
			}
		}
	}
	fmt.Printf("%d graphs of %d nodes and %d edges: checksum %d\n", count, n, m, check)
}
