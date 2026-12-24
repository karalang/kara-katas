// LeetCode #3510 bench -- Go: the star arm (a
// container/heap min-heap of (sum, left
// index) pairs over prev/next/alive
// linked-list arrays, a descent count, and
// lazy stale-entry validation) on 5 random
// cases of 100000 values in
// -1000000000..=1000000000 from the LCG
// (seed 3510; each value combining two LCG
// outputs). Random signed values merge
// almost all the way down to one element, so
// each case does about 100000 merges.
// Generation is inside the timed region. The
// checksum folds in each answer.
package main

import (
	"container/heap"
	"fmt"
)

type pair struct {
	sum  int64
	left int
}

type pairHeap []pair

func (h pairHeap) Len() int { return len(h) }
func (h pairHeap) Less(i, j int) bool {
	if h[i].sum != h[j].sum {
		return h[i].sum < h[j].sum
	}
	return h[i].left < h[j].left
}
func (h pairHeap) Swap(i, j int) { h[i], h[j] = h[j], h[i] }
func (h *pairHeap) Push(x interface{}) {
	*h = append(*h, x.(pair))
}
func (h *pairHeap) Pop() interface{} {
	old := *h
	n := len(old)
	v := old[n-1]
	*h = old[:n-1]
	return v
}

func minimumPairRemoval(nums []int64) int64 {
	n := len(nums)
	if n <= 1 {
		return 0
	}
	val := make([]int64, n)
	copy(val, nums)
	prev := make([]int, n)
	next := make([]int, n)
	alive := make([]bool, n)
	for i := 0; i < n; i++ {
		prev[i] = i - 1
		next[i] = i + 1
		alive[i] = true
	}
	next[n-1] = -1
	h := &pairHeap{}
	var descents int64
	for i := 0; i < n-1; i++ {
		if val[i] > val[i+1] {
			descents++
		}
		heap.Push(h, pair{val[i] + val[i+1], i})
	}
	var ops int64
	for descents > 0 {
		top := heap.Pop(h).(pair)
		left := top.left
		if !alive[left] {
			continue
		}
		right := next[left]
		if right < 0 || !alive[right] {
			continue
		}
		if top.sum != val[left]+val[right] {
			continue
		}
		before := prev[left]
		after := next[right]
		if before >= 0 && val[before] > val[left] {
			descents--
		}
		if val[left] > val[right] {
			descents--
		}
		if after >= 0 && val[right] > val[after] {
			descents--
		}
		val[left] += val[right]
		alive[right] = false
		next[left] = after
		if after >= 0 {
			prev[after] = left
		}
		if before >= 0 {
			if val[before] > val[left] {
				descents++
			}
			heap.Push(h, pair{val[before] + val[left], before})
		}
		if after >= 0 {
			if val[left] > val[after] {
				descents++
			}
			heap.Push(h, pair{val[left] + val[after], left})
		}
		ops++
	}
	return ops
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func nextBig(seed *int64) int64 {
	return (nextRandom(seed)*32768+nextRandom(seed))%2000000001 - 1000000000
}

func main() {
	var seed int64 = 3510
	var check int64
	for c := 0; c < 5; c++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = nextBig(&seed)
		}
		got := minimumPairRemoval(nums)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("5 random cases: checksum %d\n", check)
}
