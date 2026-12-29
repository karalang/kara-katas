// Bench for LeetCode #3634: the star
// arm on 10 queries, each at the
// constraint ceiling of n = 100000
// values, generated in the loop from
// the LCG seeded 3634 -- state = (state
// * 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws k =
// 1 + draw % 10 first, then the 100000
// values, each from two draws as 1 +
// (hi * 32768 + lo) % 1000000000, so
// values spread over the whole
// 1..1000000000 constraint range.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check
// * 131 + got) % 1000000007 and prints
// "10 cases: checksum N".
//
//

package main

import (
	"fmt"
	"sort"
)

func minRemoval(nums []int64, k int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	sorted := make([]int64, len(nums))
	copy(sorted, nums)
	sort.Slice(sorted, func(a, b int) bool {
		return sorted[a] < sorted[b]
	})
	n := int64(len(sorted))
	var best int64
	var j int64
	for i := int64(0); i < n; i++ {
		if j < i {
			j = i
		}
		for j < n && sorted[j] <= k*sorted[i] {
			j++
		}
		if j-i > best {
			best = j - i
		}
	}
	return n - best
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3634
	var check int64
	for q := 0; q < 10; q++ {
		k := 1 + nextRandom(&state)%10
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			hi := nextRandom(&state)
			lo := nextRandom(&state)
			nums = append(nums,
				1+(hi*32768+lo)%1000000000)
		}
		check = (check*131 +
			minRemoval(nums, k)) % 1000000007
	}
	fmt.Printf("10 cases: checksum %d\n", check)
}
