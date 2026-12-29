// Bench for LeetCode #3627: the star
// arm on 20 queries, each 300000 values
// generated in the loop from the LCG
// seeded 3627 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each value is 1 +
// (draw * 1000003) % 1000000000, one
// draw per value, spreading values over
// 1..10^9. Generation is inside the
// timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got)
// % 1000000007 and prints "20 cases:
// checksum N".

package main

import (
	"fmt"
	"sort"
)

func medianSum(nums []int64) int64 {
	if len(nums)%3 != 0 {
		return 0
	}
	sorted := make([]int64, len(nums))
	copy(sorted, nums)
	sort.Slice(sorted, func(a, b int) bool {
		return sorted[a] < sorted[b]
	})
	var ans int64
	for i := len(nums) / 3; i < len(nums); i += 2 {
		ans += sorted[i]
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3627
	var check int64
	for q := 0; q < 20; q++ {
		nums := make([]int64, 0, 300000)
		for i := 0; i < 300000; i++ {
			r := nextRandom(&state)
			nums = append(nums,
				1+(r*1000003)%1000000000)
		}
		check = (check*131 +
			medianSum(nums)) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
