// LeetCode #3351 -- the bench in Go, the ★ arm: count and total of the
// good subsequences ending in each value, a value `v` at index `v + 1`;
// `x` adds `c = count[x - 1] + count[x + 1] + 1` of them, summing to
// `total[x - 1] + total[x + 1] + x * c`.
package main

import "fmt"

const mod = 1000000007

func sumOfGoodSubsequences(nums []int64) int64 {
	var top int64
	for _, x := range nums {
		top = max(top, x)
	}
	count := make([]int64, top+3)
	total := make([]int64, top+3)
	for _, x := range nums {
		at := x + 1
		c := (count[at-1] + count[at+1] + 1) % mod
		s := (total[at-1] + total[at+1] + x*c) % mod
		count[at] = (count[at] + c) % mod
		total[at] = (total[at] + s) % mod
	}
	var sum int64
	for _, t := range total {
		sum = (sum + t) % mod
	}
	return sum
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 60 arrays of 100000 values, the constraints' most, all drawn before
	// any is answered: walks that step up or down by 1 and stay in 0 to
	// 10^5, from a start drawn up to 10^5
	seed := int64(3351)
	arrays := [][]int64{}
	for a := 0; a < 60; a++ {
		nums := make([]int64, 0, 100000)
		nums = append(nums, nextRandom(&seed)*3%100001)
		for i := 1; i < 100000; i++ {
			step := int64(-1)
			if nextRandom(&seed)%2 == 0 {
				step = 1
			}
			nums = append(nums, max(0, min(100000, nums[i-1]+step)))
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for _, nums := range arrays {
		s := sumOfGoodSubsequences(nums)
		total += s
		check = (check*31 + s) % 1000000007
	}
	fmt.Printf("%d arrays of 100000 values: sum %d, checksum %d\n", len(arrays), total, check)
}
