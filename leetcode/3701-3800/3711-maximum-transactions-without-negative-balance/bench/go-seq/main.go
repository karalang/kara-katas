// Bench for LeetCode #3711: the star arm
// on 200 cases generated in the loop, each
// 5000 transactions uniform in -1000..1000
// from the LCG seeded 3711 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Each case runs
// the regret greedy with a min-heap of
// taken transactions; generation is inside
// the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "200 cases: checksum N".
// Untested: no Go toolchain here.

package main

import (
	"container/heap"
	"fmt"
)

type minHeap []int64

func (h minHeap) Len() int           { return len(h) }
func (h minHeap) Less(i, j int) bool { return h[i] < h[j] }
func (h minHeap) Swap(i, j int)      { h[i], h[j] = h[j], h[i] }
func (h *minHeap) Push(x any)        { *h = append(*h, x.(int64)) }
func (h *minHeap) Pop() any {
	old := *h
	n := len(old)
	x := old[n-1]
	*h = old[:n-1]
	return x
}

func maxTransactions(transactions []int64) int64 {
	var balance int64 = 0
	taken := &minHeap{}
	heap.Init(taken)
	var count int64 = 0
	for _, x := range transactions {
		balance += x
		heap.Push(taken, x)
		count++
		if balance < 0 {
			balance -= heap.Pop(taken).(int64)
			count--
		}
	}
	return count
}

func main() {
	var seed int64 = 3711
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 200; c++ {
		transactions := make([]int64, 0, 5000)
		for t := 0; t < 5000; t++ {
			transactions = append(transactions, next()%2001-1000)
		}
		check = (check*131 + maxTransactions(transactions)) % 1000000007
	}
	fmt.Printf("200 cases: checksum %d\n", check)
}
