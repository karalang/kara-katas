// LeetCode #2542 bench, Go: the ★ arm (the indices by nums2 from the
// largest down, a min-heap of the k largest nums1 through container/heap)
// over 20 cases of 100000 pairs, 10 passes.
package main

import (
	"container/heap"
	"fmt"
	"slices"
)

var seed int64 = 2542

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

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

func maxScore(nums1, nums2 []int64, k int) int64 {
	order := make([]int, len(nums1))
	for i := range order {
		order[i] = i
	}
	slices.SortStableFunc(order, func(a, b int) int {
		switch {
		case nums2[a] > nums2[b]:
			return -1
		case nums2[a] < nums2[b]:
			return 1
		}
		return 0
	})
	h := &minHeap{}
	var sum, best int64
	for _, i := range order {
		heap.Push(h, nums1[i])
		sum += nums1[i]
		if h.Len() > k {
			sum -= heap.Pop(h).(int64)
		}
		if h.Len() == k {
			best = max(best, sum*nums2[i])
		}
	}
	return best
}

func main() {
	nums1 := make([][]int64, 20)
	nums2 := make([][]int64, 20)
	ks := make([]int, 20)
	for c := range nums1 {
		ks[c] = int(wideRandom()%100000 + 1)
		nums1[c] = make([]int64, 100000)
		nums2[c] = make([]int64, 100000)
		for i := range nums1[c] {
			nums1[c][i] = wideRandom() % 100001
			nums2[c][i] = wideRandom() % 100001
		}
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % 20
		for i := int64(0); i < 20; i++ {
			c := (start + i) % 20
			check = (check*131 + maxScore(nums1[c], nums2[c], ks[c]) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 20 cases of 100000 pairs: checksum %d\n", check)
}
