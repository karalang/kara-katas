// LeetCode #3362 -- the bench in Go, the ★ arm: a sweep from the left with
// the begun queries waiting in a `container/heap` max-heap by where they
// end; a place short of its value takes in the furthest.
package main

import (
	"container/heap"
	"fmt"
	"sort"
)

type maxHeap []int64

func (h maxHeap) Len() int           { return len(h) }
func (h maxHeap) Less(i, j int) bool { return h[i] > h[j] }
func (h maxHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *maxHeap) Push(x any)        { *h = append(*h, x.(int64)) }
func (h *maxHeap) Pop() any {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

func maxRemoval(nums []int64, queries [][2]int64) int64 {
	n := len(nums)
	order := append([][2]int64(nil), queries...)
	sort.Slice(order, func(a, b int) bool {
		if order[a][0] != order[b][0] {
			return order[a][0] < order[b][0]
		}
		return order[a][1] < order[b][1]
	})
	waiting := &maxHeap{}
	ends := make([]int64, n+1)
	var reach, used int64
	j := 0
	for i := 0; i < n; i++ {
		reach -= ends[i]
		for j < len(order) && order[j][0] == int64(i) {
			heap.Push(waiting, order[j][1])
			j++
		}
		for reach < nums[i] {
			if waiting.Len() == 0 {
				return -1
			}
			far := heap.Pop(waiting).(int64)
			if far < int64(i) {
				return -1
			}
			reach++
			ends[far+1]++
			used++
		}
	}
	return int64(len(queries)) - used
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 10^5 random ranges over 10^5 places, the constraints' most, drawn
	// once; then 28 rounds, the r-th with each place's value (i + r) % 4,
	// none above the place's reach
	seed := int64(3362)
	const n = 100000
	queries := make([][2]int64, n)
	for k := range queries {
		a := nextRandom(&seed) % n
		b := nextRandom(&seed) % n
		queries[k] = [2]int64{min(a, b), max(a, b)}
	}
	delta := make([]int64, n+1)
	for _, q := range queries {
		delta[q[0]]++
		delta[q[1]+1]--
	}
	full := make([]int64, n)
	var reach int64
	for i := 0; i < n; i++ {
		reach += delta[i]
		full[i] = reach
	}
	var total, check int64
	for r := int64(0); r < 28; r++ {
		nums := make([]int64, n)
		for i := int64(0); i < n; i++ {
			nums[i] = min((i+r)%4, full[i])
		}
		got := maxRemoval(nums, queries)
		total += got
		check = (check*31 + got + 1) % 1000000007
	}
	fmt.Printf("28 rounds over 100000 ranges: sum %d, checksum %d\n", total, check)
}
