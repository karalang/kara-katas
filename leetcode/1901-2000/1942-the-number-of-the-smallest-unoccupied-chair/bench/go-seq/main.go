package main

import (
	"container/heap"
	"fmt"
	"sort"
)

type intHeap []int64

func (h intHeap) Len() int            { return len(h) }
func (h intHeap) Less(i, j int) bool  { return h[i] < h[j] }
func (h intHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *intHeap) Push(x interface{}) { *h = append(*h, x.(int64)) }
func (h *intHeap) Pop() interface{} {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

type pairHeap [][2]int64

func (h pairHeap) Len() int { return len(h) }
func (h pairHeap) Less(i, j int) bool {
	return h[i][0] < h[j][0] || (h[i][0] == h[j][0] && h[i][1] < h[j][1])
}
func (h pairHeap) Swap(i, j int)       { h[i], h[j] = h[j], h[i] }
func (h *pairHeap) Push(x interface{}) { *h = append(*h, x.([2]int64)) }
func (h *pairHeap) Pop() interface{} {
	old := *h
	x := old[len(old)-1]
	*h = old[:len(old)-1]
	return x
}

func smallestChair(times [][2]int64, targetFriend int) int64 {
	order := make([]int, len(times))
	for i := range order {
		order[i] = i
	}
	sort.SliceStable(order, func(a, b int) bool { return times[order[a]][0] < times[order[b]][0] })
	free := &intHeap{}
	taken := &pairHeap{}
	nextChair := int64(0)
	for _, f := range order {
		arrive := times[f][0]
		for taken.Len() > 0 && (*taken)[0][0] <= arrive {
			p := heap.Pop(taken).([2]int64)
			heap.Push(free, p[1])
		}
		var chair int64
		if free.Len() > 0 {
			chair = heap.Pop(free).(int64)
		} else {
			chair = nextChair
			nextChair++
		}
		if f == targetFriend {
			return chair
		}
		heap.Push(taken, [2]int64{times[f][1], chair})
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func two(seed *int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return a*32768 + b
}

func main() {
	seed := int64(1942)
	parties := make([][][2]int64, 0, 10)
	for p := 0; p < 10; p++ {
		at := make([]int64, 100000)
		for i := range at {
			at[i] = int64(i + 1)
		}
		for i := int64(99999); i >= 1; i-- {
			j := two(&seed) % (i + 1)
			at[i], at[j] = at[j], at[i]
		}
		times := make([][2]int64, 0, 10000)
		for i := 0; i < 10000; i++ {
			leave := min(at[i]+1+two(&seed)%20000, 100000)
			times = append(times, [2]int64{at[i], leave})
		}
		parties = append(parties, times)
	}
	check := int64(0)
	for c := 0; c < 300; c++ {
		chair := smallestChair(parties[check%10], int(check%10000))
		check = (check*31 + chair + 1) % 1000000007
	}
	fmt.Printf("300 calls: checksum %d\n", check)
}
