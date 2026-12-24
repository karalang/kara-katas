// LeetCode #3506 bench -- Go: the star arm (a
// container/heap min-heap repeatedly joining
// the two smallest finishing times a <= b into
// split_time + b) on 200 random cases of 10000
// strains with times in 1..=10000 and a split
// time in 1..=10000 from the LCG (seed 3506;
// per case the 10000 times are drawn first,
// then the split time). Generation is inside
// the timed region. The checksum folds in each
// answer.
package main

import (
	"container/heap"
	"fmt"
)

type minHeap []int64

func (h minHeap) Len() int            { return len(h) }
func (h minHeap) Less(i, j int) bool  { return h[i] < h[j] }
func (h minHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x interface{}) { *h = append(*h, x.(int64)) }
func (h *minHeap) Pop() interface{} {
	old := *h
	n := len(old)
	v := old[n-1]
	*h = old[:n-1]
	return v
}

func minTime(timeReq []int64, splitTime int64) int64 {
	h := &minHeap{}
	for _, x := range timeReq {
		heap.Push(h, x)
	}
	for h.Len() > 1 {
		heap.Pop(h)
		b := heap.Pop(h).(int64)
		heap.Push(h, splitTime+b)
	}
	return heap.Pop(h).(int64)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3506
	var check int64
	for c := 0; c < 200; c++ {
		times := make([]int64, 10000)
		for i := range times {
			times[i] = 1 + nextRandom(&seed)%10000
		}
		split := 1 + nextRandom(&seed)%10000
		got := minTime(times, split)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
