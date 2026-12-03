// LeetCode #3266 -- the bench, in Go: the same two phases as
// state.kara, a binary min-heap of (value, index) while the smallest
// times the multiplier stays within the largest starting value, then the
// k left shared round-robin over the sorted values, with fast powers mod
// 10^9 + 7.
package main

import (
	"fmt"
	"sort"
)

const MOD = 1000000007

type pair struct {
	v, i int64
}

func less(a, b pair) bool {
	return a.v < b.v || (a.v == b.v && a.i < b.i)
}

func push(heap []pair, p pair) []pair {
	heap = append(heap, p)
	at := len(heap) - 1
	for at > 0 {
		up := (at - 1) / 2
		if !less(heap[at], heap[up]) {
			break
		}
		heap[at], heap[up] = heap[up], heap[at]
		at = up
	}
	return heap
}

func pop(heap []pair) []pair {
	last := len(heap) - 1
	heap[0] = heap[last]
	heap = heap[:last]
	at := 0
	for {
		l, r, best := 2*at+1, 2*at+2, at
		if l < len(heap) && less(heap[l], heap[best]) {
			best = l
		}
		if r < len(heap) && less(heap[r], heap[best]) {
			best = r
		}
		if best == at {
			break
		}
		heap[at], heap[best] = heap[best], heap[at]
		at = best
	}
	return heap
}

func power(base, exponent int64) int64 {
	result, b, e := int64(1), base%MOD, exponent
	for e > 0 {
		if e%2 == 1 {
			result = result * b % MOD
		}
		b = b * b % MOD
		e /= 2
	}
	return result
}

func getFinalState(nums []int64, k, multiplier int64) []int64 {
	if multiplier == 1 {
		return append([]int64(nil), nums...)
	}
	n := int64(len(nums))
	top := nums[0]
	for _, v := range nums {
		if v > top {
			top = v
		}
	}
	queue := make([]pair, 0, len(nums))
	for i, v := range nums {
		queue = push(queue, pair{v, int64(i)})
	}
	left := k
	for left > 0 {
		p := queue[0]
		if p.v*multiplier > top {
			break
		}
		queue = pop(queue)
		queue = push(queue, pair{p.v * multiplier, p.i})
		left--
	}
	sort.Slice(queue, func(a, b int) bool { return less(queue[a], queue[b]) })
	state := make([]int64, len(nums))
	for rank, p := range queue {
		times := left / n
		if int64(rank) < left%n {
			times++
		}
		state[p.i] = p.v % MOD * power(multiplier, times) % MOD
	}
	return state
}

var seed int64 = 3266

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 100 arrays of 5000 values from 1 to 10^9, spread over every order of
	// magnitude so that the first phase runs long, each with k = 10^9 and
	// a multiplier of 2 or 3, all drawn before any is answered
	type testCase struct {
		nums       []int64
		multiplier int64
	}
	cases := make([]testCase, 0, 100)
	for c := 0; c < 100; c++ {
		nums := make([]int64, 0)
		for j := 0; j < 5000; j++ {
			a := nextRandom()
			b := nextRandom()
			digits := 1 + nextRandom()%9
			bound := int64(1)
			for d := int64(0); d < digits; d++ {
				bound *= 10
			}
			nums = append(nums, 1+(a*32768+b)%bound)
		}
		cases = append(cases, testCase{nums, 2 + nextRandom()%2})
	}
	var total, check int64
	for _, tc := range cases {
		for _, x := range getFinalState(tc.nums, 1000000000, tc.multiplier) {
			total += x
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("100 arrays of 5000 values, k = 10^9: value sum %d, checksum %d\n", total, check)
}
