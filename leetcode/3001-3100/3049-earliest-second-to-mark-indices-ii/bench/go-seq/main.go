// LeetCode #3049 -- the bench twin of mark.kara in Go, the min-heap from
// container/heap.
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
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

func canMarkBy(nums, changeIndices, first []int64, s int) bool {
	zeroed := &minHeap{}
	free := 0
	for t := s - 1; t >= 0; t-- {
		i := changeIndices[t] - 1
		if nums[i] > 1 && first[i] == int64(t) {
			heap.Push(zeroed, nums[i])
			if free > 0 {
				free--
			} else {
				heap.Pop(zeroed)
				free++
			}
		} else {
			free++
		}
	}
	cost := int64(len(nums))
	for _, x := range nums {
		cost += x
	}
	for _, z := range *zeroed {
		cost -= z - 1
	}
	return cost <= int64(s)
}

func earliestSecondToMarkIndices(nums, changeIndices []int64) int64 {
	first := make([]int64, len(nums))
	for i := range first {
		first[i] = -1
	}
	for t, c := range changeIndices {
		if first[c-1] < 0 {
			first[c-1] = int64(t)
		}
	}
	lo, hi := 1, len(changeIndices)+1
	for lo < hi {
		mid := (lo + hi) / 2
		if canMarkBy(nums, changeIndices, first, mid) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	if lo > len(changeIndices) {
		return -1
	}
	return int64(lo)
}

var seed int64 = 3049

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n, m, rounds := 200, int64(1000), 5000, 5
	type kase struct{ nums, change []int64 }
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		var k kase
		for i := int64(0); i < n; i++ {
			high := nextRandom()
			k.nums = append(k.nums, high*30000+nextRandom())
		}
		for s := 0; s < m; s++ {
			k.change = append(k.change, 1+nextRandom()%n)
		}
		cases = append(cases, k)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, k := range cases {
			check = (check*31 + earliestSecondToMarkIndices(k.nums, k.change) + 1 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d indices and %d seconds, %d rounds: checksum %d\n", count, n, m, rounds, check)
}
