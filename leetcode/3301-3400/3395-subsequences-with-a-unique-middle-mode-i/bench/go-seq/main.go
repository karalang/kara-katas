// LeetCode #3395 bench -- Go: the star arm (fix the middle,
// sweep pair counts over compressed values) on 40 random
// arrays from the LCG: 8000..12000 values over 0..7, so
// eight distinct values and the per-middle frequency scan is
// the work. The checksum folds in each answer.
package main

import (
	"fmt"
	"sort"
)

const mod = 1000000007

func choose2(x int64) int64 { return x * (x - 1) / 2 }

func subsequencesWithMiddleMode(nums []int64) int64 {
	n := int64(len(nums))
	if n < 5 {
		return 0
	}
	vals := make([]int64, len(nums))
	copy(vals, nums)
	sort.Slice(vals, func(i, j int) bool { return vals[i] < vals[j] })
	deduped := make([]int64, 0, len(vals))
	for i, v := range vals {
		if i == 0 || v != vals[i-1] {
			deduped = append(deduped, v)
		}
	}
	vals = deduped
	codes := make([]int64, len(nums))
	for i, x := range nums {
		codes[i] = int64(sort.Search(len(vals), func(j int) bool { return vals[j] >= x }))
	}
	d := int64(len(vals))
	left := make([]int64, d)
	right := make([]int64, d)
	for i := int64(0); i < 2; i++ {
		left[codes[i]]++
	}
	for i := int64(3); i < n; i++ {
		right[codes[i]]++
	}
	var ans int64
	for i := int64(2); i < n-2; i++ {
		a := codes[i]
		la := left[a]
		ra := right[a]
		lo := i - la
		ro := n - 1 - i - ra
		var leftSq, rightSq int64
		for v := int64(0); v < d; v++ {
			if v != a {
				leftSq += left[v] * left[v]
				rightSq += right[v] * right[v]
			}
		}
		leftPairs := (lo*lo - leftSq) / 2
		rightPairs := (ro*ro - rightSq) / 2
		var tripleLeft, tripleRight int64
		for v := int64(0); v < d; v++ {
			if v != a {
				tripleLeft += left[v] * (rightPairs - right[v]*(ro-right[v]))
				tripleRight += right[v] * (leftPairs - left[v]*(lo-left[v]))
			}
		}
		cur := choose2(i)*choose2(n-1-i) -
			choose2(lo)*choose2(ro) -
			la*lo*choose2(ro) -
			choose2(lo)*ra*ro +
			la*tripleLeft +
			ra*tripleRight
		ans = (ans + cur) % mod
		left[a]++
		right[codes[i+1]]--
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3395
	var check int64
	for c := 0; c < 40; c++ {
		n := 8000 + nextRandom(&seed)%4001
		nums := make([]int64, 0, n)
		for v := int64(0); v < n; v++ {
			nums = append(nums, nextRandom(&seed)%8)
		}
		check = (check*131 + subsequencesWithMiddleMode(nums)) % 1000000007
	}
	fmt.Printf("40 random cases: checksum %d\n", check)
}
