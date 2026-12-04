// LeetCode #1383 bench -- Go: the ★ arm: the engineers taken from the
// most efficient down; the fastest k so far kept in a min-heap that gives
// up its slowest when a k + 1-th joins.
package main

import (
	"container/heap"
	"fmt"
	"sort"
)

type minHeap []int64

func (h minHeap) Len() int           { return len(h) }
func (h minHeap) Less(i, j int) bool { return h[i] < h[j] }
func (h minHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)        { *h = append(*h, x.(int64)) }
func (h *minHeap) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

func maxPerformance(n int, speed, efficiency []int32, k int) int32 {
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(a, b int) bool { return efficiency[order[a]] > efficiency[order[b]] })
	fastest := &minHeap{}
	total, best := int64(0), int64(0)
	for _, i := range order {
		heap.Push(fastest, int64(speed[i]))
		total += int64(speed[i])
		if fastest.Len() > k {
			total -= heap.Pop(fastest).(int64)
		}
		if p := total * int64(efficiency[i]); p > best {
			best = p
		}
	}
	return int32(best % 1000000007)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func wideRandom(seed *int64) int64 {
	a := nextRandom(seed)
	return a*32768 + nextRandom(seed)
}

func main() {
	const n = 100000
	seed := int64(1383)
	speed := make([]int32, n)
	efficiency := make([]int32, n)
	for i := 0; i < n; i++ {
		speed[i] = int32(1 + nextRandom(&seed)%100000)
		efficiency[i] = int32(1 + wideRandom(&seed)%100000000)
	}
	check := int64(0)
	for round := 0; round < 40; round++ {
		seed = (seed + check) % 2147483648
		who := wideRandom(&seed) % n
		speed[who] = int32(1 + nextRandom(&seed)%100000)
		efficiency[who] = int32(1 + wideRandom(&seed)%100000000)
		k := 1 + wideRandom(&seed)%n
		check = (check*131 + int64(maxPerformance(n, speed, efficiency, int(k)))) % 1000000007
	}
	fmt.Printf("40 rounds over 10^5 engineers: checksum %d\n", check)
}
