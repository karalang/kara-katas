// Bench for LeetCode #3729: the star arm on
// 20000 cases generated in the loop, each a
// non-descending array of length 64 (first
// value 1..5, each later value up by 0..2,
// so equal-value runs are common) with k in
// 1..16 drawn after the array, from the LCG
// seeded 3729 (state = (state * 1103515245
// + 12345) % 2147483648, draw = state /
// 65536), continuing across cases. Each
// case runs prefix-remainder frequencies
// plus the run correction; generation is
// inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) = ((check *
// 131 + ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "20000 cases:
// checksum N".
//
// Untested: no Go toolchain here.
//
package main

import "fmt"

func numGoodSubarrays(nums []int64, k int64) int64 {
	counts := map[int64]int64{0: 1}
	var rem int64 = 0
	var ans int64 = 0
	for _, x := range nums {
		rem = (rem + x%k) % k
		ans += counts[rem]
		counts[rem]++
	}
	i := 0
	for i < len(nums) {
		j := i + 1
		for j < len(nums) && nums[j] == nums[i] {
			j++
		}
		m := int64(j - i)
		for h := int64(1); h <= m; h++ {
			if (h%k)*(nums[i]%k)%k == 0 {
				ans -= m - h
			}
		}
		i = j
	}
	return ans
}

func main() {
	var seed int64 = 3729
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 20000; c++ {
		nums := make([]int64, 0, 64)
		v := 1 + next()%5
		nums = append(nums, v)
		for t := 1; t < 64; t++ {
			v += next() % 3
			nums = append(nums, v)
		}
		k := 1 + next()%16
		check = ((check*131+numGoodSubarrays(nums, k))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
