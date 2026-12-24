// LeetCode #2473 bench -- Go: the star arm (one
// multi-source Dijkstra seeded at every city's apple
// price, roads priced (k + 1) times their cost) on 300
// random cases from the LCG at the constraint limits:
// 1000 cities, 2000 road attempts (self-loops skipped,
// repeats allowed), road costs and apple prices
// 1..32768 (the LCG output range, shifted by one),
// k 1..100.
package main

import (
	"container/heap"
	"fmt"
)

type entry struct{ d, u int64 }

type entryHeap []entry

func (h entryHeap) Len() int { return len(h) }
func (h entryHeap) Less(i, j int) bool {
	if h[i].d != h[j].d {
		return h[i].d < h[j].d
	}
	return h[i].u < h[j].u
}
func (h entryHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *entryHeap) Push(x any)        { *h = append(*h, x.(entry)) }
func (h *entryHeap) Pop() any {
	old := *h
	e := old[len(old)-1]
	*h = old[:len(old)-1]
	return e
}

func minCost(n int64, roads [][]int64, appleCost []int64, k int64) []int64 {
	adj := make([][][2]int64, n)
	for _, r := range roads {
		adj[r[0]-1] = append(adj[r[0]-1], [2]int64{r[1] - 1, r[2]})
		adj[r[1]-1] = append(adj[r[1]-1], [2]int64{r[0] - 1, r[2]})
	}
	answer := make([]int64, n)
	copy(answer, appleCost)
	h := &entryHeap{}
	for i := int64(0); i < n; i++ {
		heap.Push(h, entry{answer[i], i})
	}
	for h.Len() > 0 {
		e := heap.Pop(h).(entry)
		if e.d == answer[e.u] {
			for _, vw := range adj[e.u] {
				nd := e.d + (k+1)*vw[1]
				if nd < answer[vw[0]] {
					answer[vw[0]] = nd
					heap.Push(h, entry{nd, vw[0]})
				}
			}
		}
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2473
	var check int64
	for c := 0; c < 300; c++ {
		var n int64 = 1000
		var roads [][]int64
		for i := 0; i < 2000; i++ {
			a := 1 + nextRandom(&seed)%n
			b := 1 + nextRandom(&seed)%n
			w := 1 + nextRandom(&seed)
			if a != b {
				roads = append(roads, []int64{a, b, w})
			}
		}
		var appleCost []int64
		for i := int64(0); i < n; i++ {
			appleCost = append(appleCost, 1+nextRandom(&seed))
		}
		k := 1 + nextRandom(&seed)%100
		for _, got := range minCost(n, roads, appleCost, k) {
			check = (check*131 + got) % 1000000007
		}
	}
	fmt.Printf("300 random cases: checksum %d\n", check)
}
