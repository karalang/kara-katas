// LeetCode #3397 bench -- Go: the star arm (sort, then assign each
// element the smallest free value in [v - k, v + k]) on
// 200 random arrays from the LCG: 20000 values in
// 0..32767 with k in 0..20 drawn per case. The checksum
// folds in each answer.
package main

import (
	"fmt"
	"sort"
)

func maxDistinctElements(nums []int64, k int64) int64 {
	a := make([]int64, len(nums))
	copy(a, nums)
	sort.Slice(a, func(i, j int) bool { return a[i] < a[j] })
	var prev int64
	havePrev := false
	var count int64
	for _, v := range a {
		lo := v - k
		if havePrev && prev+1 > lo {
			lo = prev + 1
		}
		if lo <= v+k {
			count++
			prev = lo
			havePrev = true
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3397
	var check int64
	for c := 0; c < 200; c++ {
		k := nextRandom(&seed) % 21
		nums := make([]int64, 0, 20000)
		for v := 0; v < 20000; v++ {
			nums = append(nums, nextRandom(&seed)%32768)
		}
		check = (check*131 + maxDistinctElements(nums, k)) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
