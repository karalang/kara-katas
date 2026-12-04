// LeetCode #3318 -- the bench, in Go, the same as xsum.kara: each window
// on its own, a count for each value from 1 to 50, the values that
// occur sorted by count and then by value, both falling, and the first
// x of them summed as value times count.
package main

import (
	"fmt"
	"sort"
)

type pair struct{ count, value int64 }

func findXSum(nums []int64, k, x int64) []int64 {
	sums := []int64{}
	for start := int64(0); start < int64(len(nums))-k+1; start++ {
		count := make([]int64, 51)
		for i := start; i < start+k; i++ {
			count[nums[i]]++
		}
		present := []pair{}
		for v := int64(1); v <= 50; v++ {
			if count[v] > 0 {
				present = append(present, pair{count[v], v})
			}
		}
		sort.Slice(present, func(a, b int) bool {
			if present[a].count != present[b].count {
				return present[a].count > present[b].count
			}
			return present[a].value > present[b].value
		})
		sum := int64(0)
		for i := int64(0); i < x && i < int64(len(present)); i++ {
			sum += present[i].count * present[i].value
		}
		sums = append(sums, sum)
	}
	return sums
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

type kase struct {
	nums []int64
	k, x int64
}

func main() {
	// 50000 arrays of 50 numbers, the constraints' most, each from 1 to a
	// top drawn from 1 to 50, with k from 1 to 50 and x from 1 to k, all
	// drawn before any is answered
	seed := int64(3318)
	cases := []kase{}
	for c := 0; c < 50000; c++ {
		top := 1 + nextRandom(&seed)%50
		nums := make([]int64, 50)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%top
		}
		k := 1 + nextRandom(&seed)%50
		x := 1 + nextRandom(&seed)%k
		cases = append(cases, kase{nums, k, x})
	}
	total, check := int64(0), int64(0)
	for _, c := range cases {
		for _, s := range findXSum(c.nums, c.k, c.x) {
			total += s
			check = (check*31 + s) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 50 numbers: sum %d, checksum %d\n", len(cases), total, check)
}
