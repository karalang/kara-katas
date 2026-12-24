// LeetCode #3462 bench -- Go: the star arm (sort each row
// descending, stream its limits[i] prefix through a
// min-heap capped at k) on 100 random 200 x 200 grids
// from the LCG, values in 0..100000, every row's limit
// 100 and k = 5000. The checksum folds in each answer.
package main

import (
	"container/heap"
	"fmt"
	"sort"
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

func maxSum(grid [][]int64, limits []int64, k int64) int64 {
	h := &minHeap{}
	heap.Init(h)
	for i, row := range grid {
		sorted := make([]int64, len(row))
		copy(sorted, row)
		sort.Slice(sorted, func(a, b int) bool { return sorted[a] > sorted[b] })
		for j := int64(0); j < limits[i]; j++ {
			heap.Push(h, sorted[j])
			if int64(h.Len()) > k {
				heap.Pop(h)
			}
		}
	}
	var total int64
	for _, v := range *h {
		total += v
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3462
	var check int64
	limits := make([]int64, 200)
	for i := range limits {
		limits[i] = 100
	}
	for c := 0; c < 100; c++ {
		grid := make([][]int64, 200)
		for i := range grid {
			row := make([]int64, 200)
			for j := range row {
				row[j] = nextRandom(&seed) % 100000
			}
			grid[i] = row
		}
		check = (check*131 + maxSum(grid, limits, 5000)) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
