// LeetCode #3471 bench -- Go: the star arm (k = 1
// largest occurring once via a map, k = n the
// maximum, otherwise the larger unique endpoint) on
// 100 random arrays of n = 100000 from the LCG, values
// in 0..50, scaled far beyond the n <= 50 constraint
// so the work is measurable. k cycles 1, n, n / 2 by
// case index so all three branches run; at this n and
// value range every value repeats, so the k = 1 and
// middle answers saturate at -1 and k = n at 50, but
// each branch still scans the whole array. The
// checksum folds in each answer + 1.
package main

import "fmt"

func largestInteger(nums []int64, k int64) int64 {
	n := int64(len(nums))
	if k == 1 {
		counts := make(map[int64]int64)
		for _, x := range nums {
			counts[x]++
		}
		var ans int64 = -1
		for x, c := range counts {
			if c == 1 && x > ans {
				ans = x
			}
		}
		return ans
	}
	if k == n {
		var ans int64 = -1
		for _, x := range nums {
			if x > ans {
				ans = x
			}
		}
		return ans
	}
	endpoint := func(i int) int64 {
		var count int64
		for _, x := range nums {
			if x == nums[i] {
				count++
			}
		}
		if count == 1 {
			return nums[i]
		}
		return -1
	}
	first := endpoint(0)
	last := endpoint(len(nums) - 1)
	if first > last {
		return first
	}
	return last
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3471
	var check int64
	for c := 0; c < 100; c++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums, nextRandom(&seed)%51)
		}
		var k int64
		if c%3 == 0 {
			k = 1
		} else if c%3 == 1 {
			k = 100000
		} else {
			k = 50000
		}
		check = (check*131 + largestInteger(nums, k) + 1) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
