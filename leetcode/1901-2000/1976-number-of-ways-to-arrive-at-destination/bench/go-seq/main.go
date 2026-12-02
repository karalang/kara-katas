// LeetCode #1976 bench: ten road maps of 200 intersections and 4000 roads
// of times from 1 to 3 drawn once; then 2000 calls of the ★ arm, each on
// the map the checksum so far picks.
package main

import (
	"container/heap"
	"fmt"
	"math"
)

const mod = 1000000007

type item struct {
	d int64
	u int
}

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

type edge struct {
	v int
	t int64
}

// Dijkstra from 0 over a smallest-first heap of (time, node); each node's
// ways are the sum of the ways of the nodes it is reached from at its
// shortest time, settled before it, as a road has a positive time
func countPaths(n int, roads [][]int64) int64 {
	adj := make([][]edge, n)
	for _, r := range roads {
		adj[r[0]] = append(adj[r[0]], edge{int(r[1]), r[2]})
		adj[r[1]] = append(adj[r[1]], edge{int(r[0]), r[2]})
	}
	dist := make([]int64, n)
	ways := make([]int64, n)
	for i := range dist {
		dist[i] = math.MaxInt64
	}
	dist[0] = 0
	ways[0] = 1
	q := &queue{{0, 0}}
	for q.Len() > 0 {
		it := heap.Pop(q).(item)
		if it.d > dist[it.u] {
			continue
		}
		for _, e := range adj[it.u] {
			reach := it.d + e.t
			if reach < dist[e.v] {
				dist[e.v] = reach
				ways[e.v] = ways[it.u]
				heap.Push(q, item{reach, e.v})
			} else if reach == dist[e.v] {
				ways[e.v] = (ways[e.v] + ways[it.u]) % mod
			}
		}
	}
	return ways[n-1]
}

var seed int64 = 1976

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

// a connected road map: each node from 1 up joined to a random one before
// it, then `extra` more roads between pairs not yet joined
func randomRoads(n, extra, most int64) [][]int64 {
	seen := map[int64]bool{}
	var roads [][]int64
	for v := int64(1); v < n; v++ {
		u := nextRandom() % v
		seen[u*n+v] = true
		roads = append(roads, []int64{v, u, 1 + nextRandom()%most})
	}
	for left := extra; left > 0; {
		a := nextRandom() % n
		b := nextRandom() % n
		key := min(a, b)*n + max(a, b)
		if a != b && !seen[key] {
			seen[key] = true
			roads = append(roads, []int64{a, b, 1 + nextRandom()%most})
			left--
		}
	}
	return roads
}

func main() {
	maps := make([][][]int64, 10)
	for k := range maps {
		maps[k] = randomRoads(200, 3801, 3)
	}
	var check int64
	for i := 0; i < 2000; i++ {
		check = (check*31 + countPaths(200, maps[check%10])) % mod
	}
	fmt.Printf("2000 calls: checksum %d\n", check)
}
