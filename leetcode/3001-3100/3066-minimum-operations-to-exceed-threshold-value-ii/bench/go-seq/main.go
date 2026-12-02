// LeetCode #3066 -- the bench twin of merge.kara in Go: a binary min-heap
// over a slice, sifted by hand, pushed one value at a time.
package main

import "fmt"

type minHeap []int64

func (h *minHeap) push(v int64) {
	*h = append(*h, v)
	a := *h
	i := len(a) - 1
	for i > 0 {
		p := (i - 1) / 2
		if a[p] <= a[i] {
			break
		}
		a[p], a[i] = a[i], a[p]
		i = p
	}
}

func (h *minHeap) pop() int64 {
	a := *h
	top := a[0]
	last := len(a) - 1
	a[0] = a[last]
	a = a[:last]
	i := 0
	for {
		l, r, m := 2*i+1, 2*i+2, i
		if l < len(a) && a[l] < a[m] {
			m = l
		}
		if r < len(a) && a[r] < a[m] {
			m = r
		}
		if m == i {
			break
		}
		a[m], a[i] = a[i], a[m]
		i = m
	}
	*h = a
	return top
}

func minOperations(nums []int64, k int64, h *minHeap) int64 {
	*h = (*h)[:0]
	for _, v := range nums {
		h.push(v)
	}
	ops := int64(0)
	for (*h)[0] < k {
		x := h.pop()
		y := h.pop()
		h.push(2*x + y)
		ops++
	}
	return ops
}

var seed int64 = 3066

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 2000, 1000, 3
	cases := make([][]int64, 0, count)
	ks := make([]int64, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, 0, size)
		for i := 0; i < size; i++ {
			hi := nextRandom()
			nums = append(nums, 1+(hi*32768+nextRandom())%1000000)
		}
		hi := nextRandom()
		ks = append(ks, 1+(hi*32768+nextRandom())%3000000)
		cases = append(cases, nums)
	}
	h := make(minHeap, 0, size)
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for c := 0; c < count; c++ {
			ops := minOperations(cases[c], ks[c]+int64(round), &h)
			check = (check*31 + ops + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, size, rounds, check)
}
