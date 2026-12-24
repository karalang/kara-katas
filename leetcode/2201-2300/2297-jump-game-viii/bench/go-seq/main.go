// LeetCode #2297 bench -- Go: the star arm (monotonic stacks build
// the at-most-two-edges-per-index jump graph, then Dijkstra with a
// binary heap) on 500 random cases from the LCG: n = 2000, values
// and costs in 0..999, interleaved draws.
package main

import "fmt"

type entry struct {
	d int64
	u int64
}

func minCost(nums, costs []int64) int64 {
	n := int64(len(nums))
	if n <= 1 {
		return 0
	}
	nextGE := make([]int64, n)
	nextLT := make([]int64, n)
	var geStack, ltStack []int64
	for i := n - 1; i >= 0; i-- {
		for len(geStack) > 0 && nums[geStack[len(geStack)-1]] < nums[i] {
			geStack = geStack[:len(geStack)-1]
		}
		nextGE[i] = -1
		if len(geStack) > 0 {
			nextGE[i] = geStack[len(geStack)-1]
		}
		geStack = append(geStack, i)
		for len(ltStack) > 0 && nums[ltStack[len(ltStack)-1]] >= nums[i] {
			ltStack = ltStack[:len(ltStack)-1]
		}
		nextLT[i] = -1
		if len(ltStack) > 0 {
			nextLT[i] = ltStack[len(ltStack)-1]
		}
		ltStack = append(ltStack, i)
	}
	dist := make([]int64, n)
	for i := range dist {
		dist[i] = 100000000000000
	}
	dist[0] = 0
	heap := []entry{{0, 0}}
	push := func(e entry) {
		heap = append(heap, e)
		for p := len(heap) - 1; p > 0; {
			parent := (p - 1) / 2
			if heap[parent].d <= heap[p].d {
				break
			}
			heap[parent], heap[p] = heap[p], heap[parent]
			p = parent
		}
	}
	pop := func() entry {
		top := heap[0]
		last := heap[len(heap)-1]
		heap = heap[:len(heap)-1]
		if len(heap) > 0 {
			heap[0] = last
			for p := 0; ; {
				l, r, m := 2*p+1, 2*p+2, p
				if l < len(heap) && heap[l].d < heap[m].d {
					m = l
				}
				if r < len(heap) && heap[r].d < heap[m].d {
					m = r
				}
				if m == p {
					break
				}
				heap[p], heap[m] = heap[m], heap[p]
				p = m
			}
		}
		return top
	}
	for len(heap) > 0 {
		e := pop()
		if e.d != dist[e.u] {
			continue
		}
		if e.u == n-1 {
			return e.d
		}
		for _, v := range [2]int64{nextGE[e.u], nextLT[e.u]} {
			if v >= 0 {
				nd := e.d + costs[v]
				if nd < dist[v] {
					dist[v] = nd
					push(entry{nd, v})
				}
			}
		}
	}
	return dist[n-1]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2297
	var check int64
	for c := 0; c < 500; c++ {
		nums := make([]int64, 0, 2000)
		costs := make([]int64, 0, 2000)
		for i := 0; i < 2000; i++ {
			nums = append(nums, nextRandom(&seed)%1000)
			costs = append(costs, nextRandom(&seed)%1000)
		}
		got := minCost(nums, costs)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("500 random cases: checksum %d\n", check)
}
