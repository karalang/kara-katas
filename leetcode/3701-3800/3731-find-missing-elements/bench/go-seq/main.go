// Bench for LeetCode #3731: the star
// arm on 5000 cases generated in the
// loop, each 128 unique values (first
// value 1..5, each later value up by
// 1..3, so 0..2 integers are missing
// between neighbours) shuffled by
// Fisher-Yates, from the LCG seeded
// 3731 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Each case sorts a copy and
// enumerates the gaps between
// adjacent values; generation is
// inside the timed region for every
// implementation. The sink folds each
// answer's length and then its values
// with fold(check, v) = ((check * 131
// + v) % 1000000007 + 1000000007) %
// 1000000007 and prints "5000 cases:
// checksum N". Untested: no Go
// toolchain here.

package main

import (
	"fmt"
	"sort"
)

func findMissingElements(nums []int64) []int64 {
	a := make([]int64, len(nums))
	copy(a, nums)
	sort.Slice(a, func(i, j int) bool {
		return a[i] < a[j]
	})
	ans := []int64{}
	if len(a) < 2 {
		return ans
	}
	for i := 0; i+1 < len(a); i++ {
		for x := a[i] + 1; x < a[i+1]; x++ {
			ans = append(ans, x)
		}
	}
	return ans
}

func main() {
	var seed int64 = 3731
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64
	for c := 0; c < 5000; c++ {
		nums := make([]int64, 0, 128)
		v := 1 + next()%5
		for i := 0; i < 128; i++ {
			if i > 0 {
				v += 1 + next()%3
			}
			nums = append(nums, v)
		}
		for i := int64(127); i > 0; i-- {
			j := next() % (i + 1)
			nums[i], nums[j] = nums[j], nums[i]
		}
		ans := findMissingElements(nums)
		check = ((check*131+int64(len(ans)))%1000000007 +
			1000000007) % 1000000007
		for _, x := range ans {
			check = ((check*131+x)%1000000007 +
				1000000007) % 1000000007
		}
	}
	fmt.Printf("5000 cases: checksum %d\n", check)
}
