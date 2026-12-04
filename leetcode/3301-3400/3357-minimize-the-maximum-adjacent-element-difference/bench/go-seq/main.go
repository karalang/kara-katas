// LeetCode #3357 -- the bench in Go, the ★ arm: a binary search on the
// answer d, with fill-in values x = lo + d and y = hi - d, and each run
// of missing values checked against its ends.
package main

import (
	"fmt"
	"math"
)

func absd(v int64) int64 {
	if v < 0 {
		return -v
	}
	return v
}

func fits(nums []int64, d int64) bool {
	n := len(nums)
	var lo, hi int64 = math.MaxInt64, math.MinInt64
	for i := 0; i < n; i++ {
		if nums[i] == -1 {
			continue
		}
		if i > 0 && nums[i-1] != -1 && absd(nums[i]-nums[i-1]) > d {
			return false
		}
		if (i > 0 && nums[i-1] == -1) || (i+1 < n && nums[i+1] == -1) {
			lo = min(lo, nums[i])
			hi = max(hi, nums[i])
		}
	}
	if lo > hi {
		return true
	}
	x := lo + d
	y := max(hi-d, x)
	i := 0
	for i < n {
		if nums[i] != -1 {
			i++
			continue
		}
		start := i
		for i < n && nums[i] == -1 {
			i++
		}
		var ends []int64
		if start > 0 {
			ends = append(ends, nums[start-1])
		}
		if i < n {
			ends = append(ends, nums[i])
		}
		one := false
		for _, c := range []int64{x, y} {
			all := true
			for _, e := range ends {
				if absd(e-c) > d {
					all = false
				}
			}
			if all {
				one = true
				break
			}
		}
		if one {
			continue
		}
		if len(ends) == 2 && i-start >= 2 && y-x <= d {
			a, b := ends[0], ends[1]
			if (absd(a-x) <= d && absd(b-y) <= d) || (absd(a-y) <= d && absd(b-x) <= d) {
				continue
			}
		}
		return false
	}
	return true
}

func minDifference(nums []int64) int64 {
	var lo, hi int64 = 0, 1000000000
	for lo < hi {
		mid := (lo + hi) / 2
		if fits(nums, mid) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 4 arrays of 10^5 values, the constraints' most, all drawn before any
	// is answered: a walk that steps by up to 1000 either way from 5 * 10^8,
	// with about one in three missing
	seed := int64(3357)
	var arrays [][]int64
	for j := 0; j < 4; j++ {
		nums := make([]int64, 0, 100000)
		level := int64(500000000)
		for i := 0; i < 100000; i++ {
			level += nextRandom(&seed)%2001 - 1000
			if nextRandom(&seed)%3 == 0 {
				nums = append(nums, -1)
			} else {
				nums = append(nums, level)
			}
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for _, nums := range arrays {
		got := minDifference(nums)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("%d arrays of 100000 values: sum %d, checksum %d\n", len(arrays), total, check)
}
