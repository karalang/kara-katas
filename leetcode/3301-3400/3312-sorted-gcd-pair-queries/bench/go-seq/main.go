// LeetCode #3312 -- the bench, in Go, the same as gcd.kara: pairs
// counted by their gcd from the top down, m(m - 1)/2 pairs among the m
// multiples of g less those already counted at 2g, 3g, ...; running
// totals over g, and each query answered by sort.Search for the first
// total past it.
package main

import (
	"fmt"
	"sort"
)

func gcdValues(nums, queries []int64) []int64 {
	top := int64(0)
	for _, x := range nums {
		if x > top {
			top = x
		}
	}
	count := make([]int64, top+1)
	for _, x := range nums {
		count[x]++
	}
	exact := make([]int64, top+1)
	for g := top; g >= 1; g-- {
		m, above := int64(0), int64(0)
		for k := g; k <= top; k += g {
			m += count[k]
		}
		for k := 2 * g; k <= top; k += g {
			above += exact[k]
		}
		exact[g] = m*(m-1)/2 - above
	}
	upto := make([]int64, top+1)
	for g := int64(1); g <= top; g++ {
		upto[g] = upto[g-1] + exact[g]
	}
	out := make([]int64, len(queries))
	for i, q := range queries {
		out[i] = int64(sort.Search(len(upto), func(j int) bool { return upto[j] > q }))
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 30 arrays of 100000 numbers from 1 to 50000, the constraints' most,
	// each with 100000 queries over all its pairs, all drawn before any
	// is answered
	n := int64(100000)
	pairs := n * (n - 1) / 2
	seed := int64(3312)
	numsAll := [][]int64{}
	queriesAll := [][]int64{}
	for c := 0; c < 30; c++ {
		nums := make([]int64, n)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%50000
		}
		queries := make([]int64, n)
		for i := range queries {
			a := nextRandom(&seed)
			b := nextRandom(&seed)
			d := nextRandom(&seed)
			queries[i] = ((a*32768+b)*32768 + d) % pairs
		}
		numsAll = append(numsAll, nums)
		queriesAll = append(queriesAll, queries)
	}
	total, check := int64(0), int64(0)
	for c := range numsAll {
		for _, x := range gcdValues(numsAll[c], queriesAll[c]) {
			total += x
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d numbers: sum %d, checksum %d\n", len(numsAll), n, total, check)
}
