// LeetCode #1962 bench: ten lists of 10^5 random piles of 1 to 10^4
// stones built once, then 50 calls of the ★ arm, each on the list the
// checksum so far picks with 10^5 operations.

package main

import (
	"container/heap"
	"fmt"
)

// a max-heap of piles through container/heap
type maxHeap []int64

func (h maxHeap) Len() int            { return len(h) }
func (h maxHeap) Less(i, j int) bool  { return h[i] > h[j] }
func (h maxHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *maxHeap) Push(x interface{}) { *h = append(*h, x.(int64)) }
func (h *maxHeap) Pop() interface{} {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[:n-1]
	return x
}

// the largest pile halved each time
func minStoneSum(piles []int64, k int) int64 {
	h := make(maxHeap, len(piles))
	copy(h, piles)
	heap.Init(&h)
	for j := 0; j < k; j++ {
		top := heap.Pop(&h).(int64)
		heap.Push(&h, top-top/2)
	}
	total := int64(0)
	for _, x := range h {
		total += x
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1962)
	lists := make([][]int64, 0, 10)
	for t := 0; t < 10; t++ {
		piles := make([]int64, 100000)
		for i := range piles {
			piles[i] = 1 + nextRandom(&seed)%10000
		}
		lists = append(lists, piles)
	}
	check := int64(0)
	for c := 0; c < 50; c++ {
		check = (check*31 + minStoneSum(lists[check%10], 100000)) % 1000000007
	}
	fmt.Printf("50 calls: checksum %d\n", check)
}
