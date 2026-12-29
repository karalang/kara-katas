// Bench for LeetCode #3644: the star arm on
// 20 queries, each at the constraint ceiling
// of n = 100000, generated in the loop from
// the LCG seeded 3644 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continuing across queries.
// Each query first draws an aligned segment
// start lo = (draw % 12) * 8192, fills the
// identity permutation 0..99999, then
// Fisher-Yates shuffles only the segment
// lo..lo + 8191 (for i from 8191 down to 1,
// swap position lo + i with lo + j for j
// uniform in 0..i), so the permutation is
// sorted outside one aligned 8192 block and
// the misplaced values all share the block's
// high bits: the answer is lo itself on
// every query here, varying from 0 to 90112,
// rather than the 0 a full shuffle of
// 0..99999 would almost surely give. The
// star arm still scans all 100000 positions
// and folds roughly 8192 misplaced values
// per query. Generation is inside the timed
// region for every implementation. The sink
// folds every answer as check = (check * 131
// + ans) % 1000000007 and prints "20 cases:
// checksum N".
//

package main

import "fmt"

func sortPermutation(nums []int64) int64 {
	var ans int64
	found := false
	for i := int64(0); i < int64(len(nums)); i++ {
		if nums[i] != i {
			if found {
				ans &= nums[i]
			} else {
				ans = nums[i]
				found = true
			}
		}
	}
	if found {
		return ans
	}
	return 0
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3644
	var check int64
	for q := 0; q < 20; q++ {
		lo := (nextRandom(&state) % 12) * 8192
		nums := make([]int64, 0, 100000)
		for i := int64(0); i < 100000; i++ {
			nums = append(nums, i)
		}
		for i := int64(8191); i > 0; i-- {
			j := nextRandom(&state) % (i + 1)
			nums[lo+i], nums[lo+j] =
				nums[lo+j], nums[lo+i]
		}
		got := sortPermutation(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
