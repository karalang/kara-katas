// Bench for LeetCode #3650: the star
// arm on 120 cases generated in the
// loop. Each case has n = 1000 nodes
// and m = 6999 edges drawn from the
// LCG seeded 3650 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across cases. First a chain of 999
// edges (i, i + 1) of weight 10, which
// alone would cost 9990. Then 6000
// random edges spanning forward: u
// uniform in 0..949, span uniform in
// 1..50, v = u + span. Half point
// forward, u -> v with weight
// max(1, 10 * span - draw % 30); half
// point backward, v -> u with weight
// max(1, 5 * span - draw % 15), so the
// cheap way along them is the reversal
// u -> v at twice the weight. Either
// way a random edge undercuts the chain
// over its span by a little, never by
// enough to settle the destination
// early: labels sweep essentially the
// whole graph, forward traversals and
// reversals competing for every label,
// and answers land near 5900.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans + 2) %
// 1000000007 and prints "120 cases:
// checksum N".

package main

import "fmt"

type item struct {
	d int64
	u int64
}

func heapPush(heap []item, it item) []item {
	heap = append(heap, it)
	i := len(heap) - 1
	for i > 0 {
		p := (i - 1) / 2
		if heap[p].d < heap[i].d ||
			(heap[p].d == heap[i].d &&
				heap[p].u <= heap[i].u) {
			break
		}
		heap[p], heap[i] = heap[i], heap[p]
		i = p
	}
	return heap
}

func heapPop(heap []item) (item, []item) {
	top := heap[0]
	last := heap[len(heap)-1]
	heap = heap[:len(heap)-1]
	if len(heap) > 0 {
		heap[0] = last
		i := 0
		for {
			l := 2*i + 1
			r := 2*i + 2
			s := i
			if l < len(heap) &&
				(heap[l].d < heap[s].d ||
					(heap[l].d == heap[s].d &&
						heap[l].u < heap[s].u)) {
				s = l
			}
			if r < len(heap) &&
				(heap[r].d < heap[s].d ||
					(heap[r].d == heap[s].d &&
						heap[r].u < heap[s].u)) {
				s = r
			}
			if s == i {
				break
			}
			heap[s], heap[i] = heap[i], heap[s]
			i = s
		}
	}
	return top, heap
}

func minCost(n int64, edges [][3]int64) int64 {
	if n < 1 {
		return -1
	}
	if n == 1 {
		return 0
	}
	adj := make([][][2]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]],
			[2]int64{e[1], e[2]})
		adj[e[1]] = append(adj[e[1]],
			[2]int64{e[0], 2 * e[2]})
	}
	dist := make([]int64, n)
	for i := range dist {
		dist[i] = 4000000000
	}
	dist[0] = 0
	var heap []item
	heap = heapPush(heap, item{0, 0})
	for len(heap) > 0 {
		var cur item
		cur, heap = heapPop(heap)
		d := cur.d
		u := cur.u
		if d != dist[u] {
			continue
		}
		if u == n-1 {
			return d
		}
		for _, e := range adj[u] {
			v := e[0]
			if d+e[1] < dist[v] {
				dist[v] = d + e[1]
				heap = heapPush(heap,
					item{d + e[1], v})
			}
		}
	}
	return -1
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	n := int64(1000)
	state := int64(3650)
	var check int64
	for c := 0; c < 120; c++ {
		edges := make([][3]int64, 0, 6999)
		for i := int64(0); i < 999; i++ {
			edges = append(edges,
				[3]int64{i, i + 1, 10})
		}
		for e := 0; e < 6000; e++ {
			u := nextRandom(&state) % 950
			span := 1 + nextRandom(&state)%50
			v := u + span
			kind := nextRandom(&state) % 2
			jit := nextRandom(&state)
			if kind == 0 {
				w := 10*span - jit%30
				if w < 1 {
					w = 1
				}
				edges = append(edges,
					[3]int64{u, v, w})
			} else {
				w := 5*span - jit%15
				if w < 1 {
					w = 1
				}
				edges = append(edges,
					[3]int64{v, u, w})
			}
		}
		ans := minCost(n, edges)
		check = (check*131 + ans + 2) % 1000000007
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
