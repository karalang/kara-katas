// LeetCode #2558 bench, Go: the ★ arm (a container/heap max-heap of the
// piles, the richest cut to its square root each second) over 200 cases
// of 1000 piles, 5 passes.
package main

import (
	"container/heap"
	"fmt"
	"math"
)

var seed int64 = 2558

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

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

func isqrt(x int64) int64 {
	r := int64(math.Sqrt(float64(x)))
	for r*r > x {
		r--
	}
	for (r+1)*(r+1) <= x {
		r++
	}
	return r
}

func pickGifts(gifts []int64, k int64) int64 {
	piles := maxHeap(append([]int64(nil), gifts...))
	heap.Init(&piles)
	for s := int64(0); s < k; s++ {
		richest := heap.Pop(&piles).(int64)
		heap.Push(&piles, isqrt(richest))
	}
	var sum int64
	for _, p := range piles {
		sum += p
	}
	return sum
}

func main() {
	cases := make([][]int64, 200)
	for c := range cases {
		cases[c] = make([]int64, 1000)
		for i := range cases[c] {
			cases[c][i] = wideRandom()%1000000000 + 1
		}
	}
	n := int64(len(cases))
	var check int64
	for pass := int64(0); pass < 5; pass++ {
		start := check % n
		k := 1000 + pass*500
		for i := int64(0); i < n; i++ {
			a := pickGifts(cases[(start+i)%n], k)
			check = (check*31 + a + pass) % 1000000007
		}
	}
	fmt.Printf("5 passes over 200 cases of 1000 piles: checksum %d\n", check)
}
