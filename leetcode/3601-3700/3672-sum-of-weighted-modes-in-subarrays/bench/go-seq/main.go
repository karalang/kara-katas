// Bench for LeetCode #3672: the star arm on
// 3 cases generated in the loop. Each case is
// 100000 elements -- the length ceiling -- drawn
// from the LCG seeded 3672, state = (state *
// 1103515245 + 12345) % 2147483648, each element
// state % 100000 + 1 after one LCG step, so
// values span the whole 1..100000 range,
// continuing across cases, with k = 5000. Each
// case runs the full star arm: a count array
// indexed by value and a lazy-deletion heap of
// (-frequency, value) pairs. Generation is
// inside the timed region for every
// implementation. The sink folds every answer as
// check = (check * 131 + ans) % 1000000007 and
// prints "3 cases: checksum N".
//

package main

import (
	"container/heap"
	"fmt"
)

type pair struct {
	negFreq int64
	val     int64
}

type pairHeap []pair

func (h pairHeap) Len() int { return len(h) }

func (h pairHeap) Less(i, j int) bool {
	if h[i].negFreq != h[j].negFreq {
		return h[i].negFreq < h[j].negFreq
	}
	return h[i].val < h[j].val
}

func (h pairHeap) Swap(i, j int) {
	h[i], h[j] = h[j], h[i]
}

func (h *pairHeap) Push(x any) {
	*h = append(*h, x.(pair))
}

func (h *pairHeap) Pop() any {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[:n-1]
	return x
}

func modeWeight(nums []int64, k int64) int64 {
	if k <= 0 || k > int64(len(nums)) {
		return 0
	}
	var m int64
	for _, v := range nums {
		if v > m {
			m = v
		}
	}
	cnt := make([]int64, m+1)
	h := &pairHeap{}
	heap.Init(h)
	var ans int64
	for i, x := range nums {
		cnt[x]++
		heap.Push(h, pair{-cnt[x], x})
		if int64(i) >= k {
			y := nums[int64(i)-k]
			cnt[y]--
			heap.Push(h, pair{-cnt[y], y})
		}
		if int64(i) >= k-1 {
			for -(*h)[0].negFreq != cnt[(*h)[0].val] {
				heap.Pop(h)
			}
			ans += -(*h)[0].negFreq * (*h)[0].val
		}
	}
	return ans
}

func main() {
	state := int64(3672)
	var check int64
	for c := 0; c < 3; c++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			state = (state*1103515245 + 12345) % 2147483648
			nums = append(nums, state%100000+1)
		}
		ans := modeWeight(nums, 5000)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("3 cases: checksum %d\n", check)
}
