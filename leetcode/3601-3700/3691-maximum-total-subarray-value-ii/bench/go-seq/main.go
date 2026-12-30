// Bench for LeetCode #3691: the star arm on
// 20 cases generated in the loop. The LCG
// seeded 3691 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 2500 elements, each
// element state % 1000000000 after one LCG
// step, so values span 0..999999999, with
// k = 8000 subarrays asked for. Each case
// builds the sparse tables and merges the
// per-left-end value lists through a binary
// heap; the answer x folds into the sink as
// check = (check * 131 + x) % 1000000007.
// Generation is inside the timed region for
// every implementation. Prints "20 cases:
// checksum N".
//

package main

import "fmt"

type entry struct {
	value int64
	l     int64
	r     int64
}

func entryLess(a, b entry) bool {
	if a.value != b.value {
		return a.value < b.value
	}
	if a.l != b.l {
		return a.l < b.l
	}
	return a.r < b.r
}

type maxHeap []entry

func (h *maxHeap) push(e entry) {
	*h = append(*h, e)
	i := len(*h) - 1
	for i > 0 {
		parent := (i - 1) / 2
		if !entryLess((*h)[parent], (*h)[i]) {
			break
		}
		(*h)[parent], (*h)[i] = (*h)[i], (*h)[parent]
		i = parent
	}
}

func (h *maxHeap) pop() entry {
	top := (*h)[0]
	last := len(*h) - 1
	(*h)[0] = (*h)[last]
	*h = (*h)[:last]
	i := 0
	for {
		left := 2*i + 1
		right := 2*i + 2
		best := i
		if left < len(*h) &&
			entryLess((*h)[best], (*h)[left]) {
			best = left
		}
		if right < len(*h) &&
			entryLess((*h)[best], (*h)[right]) {
			best = right
		}
		if best == i {
			break
		}
		(*h)[best], (*h)[i] = (*h)[i], (*h)[best]
		i = best
	}
	return top
}

func maxTotalValueII(nums []int64, k int64) int64 {
	n := int64(len(nums))
	if n == 0 || k <= 0 {
		return 0
	}
	total := n * (n + 1) / 2
	take := k
	if take > total {
		take = total
	}
	logs := make([]int64, n+1)
	for i := int64(2); i <= n; i++ {
		logs[i] = logs[i/2] + 1
	}
	stMax := [][]int64{append([]int64{}, nums...)}
	stMin := [][]int64{append([]int64{}, nums...)}
	for level := int64(1); (1 << level) <= n; level++ {
		step := int64(1) << (level - 1)
		count := n - (1 << level) + 1
		rowMax := make([]int64, 0, count)
		rowMin := make([]int64, 0, count)
		for i := int64(0); i < count; i++ {
			a := stMax[level-1][i]
			b := stMax[level-1][i+step]
			if b > a {
				a = b
			}
			rowMax = append(rowMax, a)
			a = stMin[level-1][i]
			b = stMin[level-1][i+step]
			if b < a {
				a = b
			}
			rowMin = append(rowMin, a)
		}
		stMax = append(stMax, rowMax)
		stMin = append(stMin, rowMin)
	}
	rangeValue := func(l, r int64) int64 {
		j := logs[r-l+1]
		span := int64(1) << j
		hi := stMax[j][l]
		if v := stMax[j][r-span+1]; v > hi {
			hi = v
		}
		lo := stMin[j][l]
		if v := stMin[j][r-span+1]; v < lo {
			lo = v
		}
		return hi - lo
	}
	heap := &maxHeap{}
	for l := int64(0); l < n; l++ {
		heap.push(entry{rangeValue(l, n-1), l, n - 1})
	}
	var ans int64
	for i := int64(0); i < take; i++ {
		top := heap.pop()
		ans += top.value
		if top.r > top.l {
			heap.push(entry{
				rangeValue(top.l, top.r-1),
				top.l, top.r - 1})
		}
	}
	return ans
}

func main() {
	state := int64(3691)
	var check int64
	for c := 0; c < 20; c++ {
		nums := make([]int64, 0, 2500)
		for i := 0; i < 2500; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				state%1000000000)
		}
		ans := maxTotalValueII(nums, 8000)
		check = (check*131 + ans) %
			1000000007
	}
	fmt.Printf("20 cases: checksum %d\n",
		check)
}
