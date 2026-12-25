// Bench for LeetCode #3594: the star arm on
// 50 cases of n = 9, k = 5, m = 5 (k and m
// at their ceilings; n = 12 makes the
// Python mirror take seconds per case, so
// the bench stops at 9), generated in the
// loop: for case c, time[i] = 1 + (c * 31 +
// i * 17) % 100 and mul[j] = (50 + (c * 37 +
// j * 53) % 151) / 100, hundredths in
// 0.50..2.00. Generation is inside the
// timed region for every implementation.
// The sink folds every answer quantized to
// thousandths -- q = -1000 for -1, else
// floor(answer * 1000 + 0.5) -- as check =
// (check * 131 + q + 1000) % 1000000007,
// and prints "50 cases: checksum N".
// Quantizing keeps the sink identical
// across implementations even if optimal
// schedules sum legs in different orders:
// every leg is a multiple of 0.01.

package main

import (
	"container/heap"
	"fmt"
	"math"
	"math/bits"
)

type entry struct {
	d     float64
	state int64
}

type entryHeap []entry

func (h entryHeap) Len() int { return len(h) }

func (h entryHeap) Less(i, j int) bool {
	if h[i].d != h[j].d {
		return h[i].d < h[j].d
	}
	return h[i].state < h[j].state
}

func (h entryHeap) Swap(i, j int) {
	h[i], h[j] = h[j], h[i]
}

func (h *entryHeap) Push(x any) {
	*h = append(*h, x.(entry))
}

func (h *entryHeap) Pop() any {
	old := *h
	n := len(old)
	item := old[n-1]
	*h = old[:n-1]
	return item
}

func minTime(n, k, m int64, time []int64,
	mul []float64) float64 {
	if n == 0 {
		return 0.0
	}
	masks := int64(1) << n
	full := masks - 1
	slowest := make([]int64, masks)
	for mask := int64(1); mask < masks; mask++ {
		var i int64
		for mask&(1<<i) == 0 {
			i++
		}
		rest := slowest[mask^(1<<i)]
		if rest > time[i] {
			slowest[mask] = rest
		} else {
			slowest[mask] = time[i]
		}
	}
	dist := make([]float64, masks*m*2)
	for s := range dist {
		dist[s] = 1e18
	}
	h := &entryHeap{}
	dist[0] = 0.0
	heap.Push(h, entry{0.0, 0})
	for h.Len() > 0 {
		top := heap.Pop(h).(entry)
		d, state := top.d, top.state
		if d > dist[state] {
			continue
		}
		side := state % 2
		stage := (state / 2) % m
		mask := state / (2 * m)
		if mask == full {
			return d
		}
		if side == 0 {
			remaining := full ^ mask
			for group := remaining; group > 0; group = (group - 1) & remaining {
				if int64(bits.OnesCount64(uint64(group))) <= k {
					leg := float64(slowest[group]) * mul[stage]
					nextStage := (stage + int64(math.Floor(leg))) % m
					next := ((mask|group)*m + nextStage)*2 + 1
					if d+leg < dist[next] {
						dist[next] = d + leg
						heap.Push(h, entry{d + leg, next})
					}
				}
			}
		} else {
			for i := int64(0); i < n; i++ {
				if mask&(1<<i) != 0 {
					leg := float64(time[i]) * mul[stage]
					nextStage := (stage + int64(math.Floor(leg))) % m
					next := ((mask^(1<<i))*m + nextStage) * 2
					if d+leg < dist[next] {
						dist[next] = d + leg
						heap.Push(h, entry{d + leg, next})
					}
				}
			}
		}
	}
	return -1.0
}

func main() {
	var check int64
	for c := int64(0); c < 50; c++ {
		time := make([]int64, 9)
		for i := int64(0); i < 9; i++ {
			time[i] = 1 + (c*31+i*17)%100
		}
		mul := make([]float64, 5)
		for j := int64(0); j < 5; j++ {
			mul[j] = float64(50+(c*37+j*53)%151) / 100.0
		}
		answer := minTime(9, 5, 5, time, mul)
		var q int64
		if answer < 0.0 {
			q = -1000
		} else {
			q = int64(math.Floor(answer*1000.0 + 0.5))
		}
		check = (check*131 + q + 1000) % 1000000007
	}
	fmt.Printf("50 cases: checksum %d\n", check)
}
