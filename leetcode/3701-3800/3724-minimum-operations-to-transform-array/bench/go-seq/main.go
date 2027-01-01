// Bench for LeetCode #3724: the star
// arm on 300 cases generated in the
// loop, each nums1 of 1000 values in
// 1..100000 then nums2 of 1001 values
// in 1..100000, from the LCG seeded
// 3724 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Each case runs the one-pass interval
// scan; generation is inside the
// timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "300 cases: checksum N".
//
// Untested: no Go toolchain here.
//
package main

import "fmt"

func minOperations(nums1 []int64, nums2 []int64) int64 {
	n := len(nums1)
	target := nums2[n]
	var total int64 = 1
	covered := false
	var extra int64 = 1000000000
	for i := 0; i < n; i++ {
		lo := min(nums1[i], nums2[i])
		hi := max(nums1[i], nums2[i])
		total += hi - lo
		if lo <= target && target <= hi {
			covered = true
		}
		d1 := nums1[i] - target
		if d1 < 0 {
			d1 = -d1
		}
		d2 := nums2[i] - target
		if d2 < 0 {
			d2 = -d2
		}
		extra = min(extra, d1)
		extra = min(extra, d2)
	}
	if !covered {
		total += extra
	}
	return total
}

func main() {
	var seed int64 = 3724
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 300; c++ {
		nums1 := make([]int64, 0, 1000)
		for t := 0; t < 1000; t++ {
			nums1 = append(nums1, 1+next()%100000)
		}
		nums2 := make([]int64, 0, 1001)
		for t := 0; t < 1001; t++ {
			nums2 = append(nums2, 1+next()%100000)
		}
		check = ((check*131+minOperations(nums1, nums2))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("300 cases: checksum %d\n", check)
}
