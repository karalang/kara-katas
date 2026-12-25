// Bench for LeetCode #3604: the star
// arm on 120 cases generated in the
// loop. Each case has n = 1000 nodes
// and m = 6999 edges drawn from the
// LCG seeded 3604 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across cases. First a chain of 999
// edges (i, i + 1) with window [4i,
// 4i + 3], which the traveller rides
// arriving at node i at time 4i - 3
// and at the destination at 3993.
// Then 6000 random edges: u uniform in
// 0..999, v = (u + 1 + draw % 999) %
// 1000 so v != u, window start max(0,
// 4v - 10 + draw % 8) and end start +
// draw % 64. Windows open in node
// order, a little before the chain
// reaches their head, so earliest
// arrivals sweep essentially the whole
// graph before the destination settles
// and the random edges compete with
// the chain for every label.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans + 2) %
// 1000000007 and prints "120 cases:
// checksum N".

package main

import "fmt"

type item struct {
	t int64
	u int64
}

func heapPush(heap []item, it item) []item {
	heap = append(heap, it)
	i := len(heap) - 1
	for i > 0 {
		p := (i - 1) / 2
		if heap[p].t < heap[i].t ||
			(heap[p].t == heap[i].t &&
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
				(heap[l].t < heap[s].t ||
					(heap[l].t == heap[s].t &&
						heap[l].u < heap[s].u)) {
				s = l
			}
			if r < len(heap) &&
				(heap[r].t < heap[s].t ||
					(heap[r].t == heap[s].t &&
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

func minTime(n int64, edges [][4]int64) int64 {
	if n < 1 {
		return -1
	}
	if n == 1 {
		return 0
	}
	adj := make([][][3]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]],
			[3]int64{e[1], e[2], e[3]})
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
		t := cur.t
		u := cur.u
		if t != dist[u] {
			continue
		}
		if u == n-1 {
			return t
		}
		for _, e := range adj[u] {
			v := e[0]
			depart := t
			if e[1] > depart {
				depart = e[1]
			}
			if depart <= e[2] &&
				depart+1 < dist[v] {
				dist[v] = depart + 1
				heap = heapPush(heap,
					item{depart + 1, v})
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
	state := int64(3604)
	var check int64
	for c := 0; c < 120; c++ {
		edges := make([][4]int64, 0, 6999)
		for i := int64(0); i < 999; i++ {
			edges = append(edges,
				[4]int64{i, i + 1, 4 * i, 4*i + 3})
		}
		for e := 0; e < 6000; e++ {
			u := nextRandom(&state) % 1000
			v := (u + 1 + nextRandom(&state)%999) % 1000
			raw := 4*v - 10 + nextRandom(&state)%8
			start := raw
			if start < 0 {
				start = 0
			}
			end := start + nextRandom(&state)%64
			edges = append(edges,
				[4]int64{u, v, start, end})
		}
		ans := minTime(n, edges)
		check = (check*131 + ans + 2) % 1000000007
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
