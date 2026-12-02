// LeetCode #3013: Divide an Array Into Subarrays With Minimum Cost II --
// the bench twin of window.kara: every place after the first ranked by
// (value, place), two Fenwick trees over the ranks counting and summing
// the sliding window, and its k - 1 smallest read by descending a power of
// two at a time.
package main

import (
	"fmt"
	"math"
	"sort"
)

func minimumCost(nums []int64, k, dist int64) int64 {
	n := int64(len(nums))
	need := k - 1
	m := n - 1
	order := make([]int64, 0, m)
	for i := int64(1); i < n; i++ {
		order = append(order, i)
	}
	sort.Slice(order, func(p, q int) bool {
		a, b := order[p], order[q]
		if nums[a] != nums[b] {
			return nums[a] < nums[b]
		}
		return a < b
	})
	rank := make([]int64, n)
	for r, i := range order {
		rank[i] = int64(r) + 1
	}
	count := make([]int64, m+1)
	total := make([]int64, m+1)
	top := int64(1)
	for top*2 <= m {
		top *= 2
	}
	best := int64(math.MaxInt64)
	for r := int64(1); r < n; r++ {
		for p := rank[r]; p <= m; p += p & -p {
			count[p]++
			total[p] += nums[r]
		}
		gone := r - dist - 1
		if gone >= 1 {
			for p := rank[gone]; p <= m; p += p & -p {
				count[p]--
				total[p] -= nums[gone]
			}
		}
		if r >= need {
			at, left, sum := int64(0), need, int64(0)
			for step := top; step > 0; step /= 2 {
				if at+step <= m && count[at+step] <= left {
					at += step
					left -= count[at]
					sum += total[at]
				}
			}
			if sum < best {
				best = sum
			}
		}
	}
	return nums[0] + best
}

var seed int64 = 3013

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	lo := nextRandom()
	return hi*65536 + lo
}

func main() {
	count, n, rounds := 10, int64(100000), int64(2)
	type kase struct {
		nums    []int64
		k, dist int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, n)
		for i := range nums {
			nums[i] = 1 + wide()%1000000000
		}
		k := 3 + wide()%(n-2)
		dist := k - 2 + wide()%(n-k+1)
		cases = append(cases, kase{nums, k, dist})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, cs := range cases {
			check = (check*31 + minimumCost(cs.nums, cs.k, cs.dist)%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, n, rounds, check)
}
