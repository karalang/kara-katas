// LeetCode #3422 bench -- Go: the star arm's window
// split (lo the lower half with the median, hi the
// upper half, sums kept alongside) on 5 arrays from
// the LCG, each 100000 values in -1000000..1000000
// (two draws combined, since one draw only reaches
// 32767), k = 50000. Go has no ordered map in the
// standard library, so the two multisets are heaps
// (lo negated) with lazy deletion: a removal only
// records the value in `delayed`, and heap tops are
// pruned before they are read. The checksum folds in
// each answer. Generation is inside the timed region.
package main

import (
	"container/heap"
	"fmt"
)

type intHeap []int64

func (h intHeap) Len() int            { return len(h) }
func (h intHeap) Less(i, j int) bool  { return h[i] < h[j] }
func (h intHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *intHeap) Push(x interface{}) { *h = append(*h, x.(int64)) }
func (h *intHeap) Pop() interface{} {
	old := *h
	n := len(old)
	v := old[n-1]
	*h = old[:n-1]
	return v
}

type window struct {
	lo      intHeap // max-heap by negation
	hi      intHeap // min-heap
	delayed map[int64]int64
	loN     int64
	hiN     int64
	loSum   int64
	hiSum   int64
}

func (w *window) pruneLo() {
	for len(w.lo) > 0 && w.delayed[-w.lo[0]] > 0 {
		v := -heap.Pop(&w.lo).(int64)
		w.delayed[v]--
	}
}

func (w *window) pruneHi() {
	for len(w.hi) > 0 && w.delayed[w.hi[0]] > 0 {
		v := heap.Pop(&w.hi).(int64)
		w.delayed[v]--
	}
}

func (w *window) median() int64 {
	w.pruneLo()
	if len(w.lo) == 0 {
		return 0
	}
	return -w.lo[0]
}

func (w *window) rebalance() {
	target := (w.loN + w.hiN + 1) / 2
	for w.loN > target {
		w.pruneLo()
		v := -heap.Pop(&w.lo).(int64)
		heap.Push(&w.hi, v)
		w.loN--
		w.hiN++
		w.loSum -= v
		w.hiSum += v
	}
	for w.loN < target && w.hiN > 0 {
		w.pruneHi()
		v := heap.Pop(&w.hi).(int64)
		heap.Push(&w.lo, -v)
		w.hiN--
		w.loN++
		w.hiSum -= v
		w.loSum += v
	}
}

func (w *window) add(x int64) {
	if w.loN == 0 || x <= w.median() {
		heap.Push(&w.lo, -x)
		w.loN++
		w.loSum += x
	} else {
		heap.Push(&w.hi, x)
		w.hiN++
		w.hiSum += x
	}
	w.rebalance()
}

func (w *window) remove(x int64) {
	// the side is decided before the lazy mark, by
	// the same rule as the star arm; the sums and
	// sizes move now, the heap entry later
	if x <= w.median() {
		w.loN--
		w.loSum -= x
	} else {
		w.hiN--
		w.hiSum -= x
	}
	w.delayed[x]++
	w.rebalance()
}

func (w *window) cost() int64 {
	med := w.median()
	return med*w.loN - w.loSum + w.hiSum - med*w.hiN
}

func minimumOperations(nums []int64, k int64) int64 {
	if k <= 0 || k > int64(len(nums)) {
		return 0
	}
	w := &window{delayed: make(map[int64]int64)}
	var ans int64 = -1
	for i, x := range nums {
		if int64(i) >= k {
			w.remove(nums[int64(i)-k])
		}
		w.add(x)
		if int64(i)+1 >= k {
			c := w.cost()
			if ans < 0 || c < ans {
				ans = c
			}
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3422
	var check int64
	for q := 0; q < 5; q++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			a := nextRandom(&seed)
			b := nextRandom(&seed)
			nums = append(nums, (a*32768+b)%2000001-1000000)
		}
		got := minimumOperations(nums, 50000)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("5 queries: checksum %d\n", check)
}
