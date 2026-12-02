// LeetCode #3092 bench -- the ★ arm's mirror: counts in a map, every new
// (count, id) on a largest-first container/heap, stale tops popped.
package main

import (
	"container/heap"
	"fmt"
)

type entry struct{ count, id int64 }
type maxHeap []entry

func (h maxHeap) Len() int { return len(h) }
func (h maxHeap) Less(i, j int) bool {
	return h[i].count > h[j].count || (h[i].count == h[j].count && h[i].id > h[j].id)
}
func (h maxHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *maxHeap) Push(x interface{}) { *h = append(*h, x.(entry)) }
func (h *maxHeap) Pop() interface{} {
	old := *h
	e := old[len(old)-1]
	*h = old[:len(old)-1]
	return e
}

func mostFrequentIDs(nums, freq []int64) []int64 {
	counts := map[int64]int64{}
	h := &maxHeap{}
	ans := make([]int64, 0, len(nums))
	for i, id := range nums {
		counts[id] += freq[i]
		heap.Push(h, entry{counts[id], id})
		for h.Len() > 0 && counts[(*h)[0].id] != (*h)[0].count {
			heap.Pop(h)
		}
		if h.Len() > 0 {
			ans = append(ans, (*h)[0].count)
		} else {
			ans = append(ans, 0)
		}
	}
	return ans
}

var seed int64 = 3092

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func steps(n, ids, most int64) ([]int64, []int64) {
	held := make([]int64, ids+1)
	nums := []int64{}
	freq := []int64{}
	for i := int64(0); i < n; i++ {
		id := 1 + nextRandom()%ids
		var f int64
		if held[id] > 0 && nextRandom()%2 == 0 {
			f = -(1 + nextRandom()%held[id])
		} else {
			f = 1 + nextRandom()%most
		}
		held[id] += f
		nums = append(nums, id)
		freq = append(freq, f)
	}
	return nums, freq
}

func main() {
	runs, n, ids := 10, int64(200000), int64(50000)
	type run struct{ nums, freq []int64 }
	cases := make([]run, runs)
	for r := range cases {
		nums, freq := steps(n, ids, 100000)
		cases[r] = run{nums, freq}
	}
	var check int64
	for _, c := range cases {
		for _, a := range mostFrequentIDs(c.nums, c.freq) {
			check = (check*31 + a) % 1000000007
		}
	}
	fmt.Printf("%d runs of %d steps over %d ids: checksum %d\n", runs, n, ids, check)
}
