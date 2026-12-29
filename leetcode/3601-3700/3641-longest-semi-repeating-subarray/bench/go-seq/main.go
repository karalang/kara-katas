// Bench for LeetCode #3641: the star arm on
// 20 queries, each at the constraint ceiling
// of n = 100000, generated in the loop from
// the LCG seeded 3641 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continuing across queries.
// Each query first draws k uniform in 20..69,
// then 100000 values uniform in 1..20000,
// inside the constraint range. With about
// fifty repeating values allowed over a
// 20000-value pool the longest window is
// roughly 1200..2000 long, so the left edge
// advances through almost the whole array and
// both map updates and the shrink loop do
// real work on every query. Generation is
// inside the timed region for every
// implementation. The sink folds every answer
// as check = (check * 131 + ans) % 1000000007
// and prints "20 cases: checksum N".
//

package main

import "fmt"

func longestSubarray(nums []int64, k int64) int64 {
	counts := make(map[int64]int64)
	var left int64
	var repeating int64
	var ans int64
	for right := int64(0); right < int64(len(nums)); right++ {
		c := counts[nums[right]] + 1
		counts[nums[right]] = c
		if c == 2 {
			repeating++
		}
		for repeating > k {
			lc := counts[nums[left]]
			if lc == 2 {
				repeating--
			}
			counts[nums[left]] = lc - 1
			left++
		}
		if right-left+1 > ans {
			ans = right - left + 1
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3641
	var check int64
	for q := 0; q < 20; q++ {
		k := 20 + nextRandom(&state)%50
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums,
				1+nextRandom(&state)%20000)
		}
		got := longestSubarray(nums, k)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
