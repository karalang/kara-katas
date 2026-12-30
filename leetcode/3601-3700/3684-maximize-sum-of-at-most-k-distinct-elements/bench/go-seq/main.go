// Bench for LeetCode #3684: the star arm on
// 20000 cases generated in the loop. The LCG
// seeded 3684 -- state = (state * 1103515245 +
// 12345) % 2147483648 -- continues across
// cases, and each case is 100 elements (the
// constraint ceiling), each element state % 100
// + 1 after one LCG step, so values span 1..100
// and duplicates are frequent. Each case takes
// its 25 largest distinct values in descending
// order -- sort, dedup, reverse, take 25 -- and
// every output element x folds into the sink as
// check = (check * 131 + x) % 1000000007.
// Generation is inside the timed region for
// every implementation. Prints "20000 cases:
// checksum N".
//

package main

import (
	"fmt"
	"sort"
)

func main() {
	state := int64(3684)
	var check int64
	for c := 0; c < 20000; c++ {
		nums := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				state%100+1)
		}
		sort.Slice(nums, func(i, j int) bool {
			return nums[i] < nums[j]
		})
		m := 0
		for i := 0; i < len(nums); i++ {
			if m == 0 || nums[i] != nums[m-1] {
				nums[m] = nums[i]
				m++
			}
		}
		nums = nums[:m]
		for i := 0; i < m/2; i++ {
			nums[i], nums[m-1-i] =
				nums[m-1-i], nums[i]
		}
		if m > 25 {
			m = 25
		}
		for i := 0; i < m; i++ {
			check = (check*131 + nums[i]) %
				1000000007
		}
	}
	fmt.Printf("20000 cases: checksum %d\n",
		check)
}
