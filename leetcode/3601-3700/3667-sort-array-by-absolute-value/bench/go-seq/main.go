// Bench for LeetCode #3667: the star arm on
// 20000 cases generated in the loop. The
// LCG seeded 3667 -- state = (state *
// 1103515245 + 12345) % 2147483648 --
// continues across cases, and each case is
// 100 elements (the reported length
// ceiling), each element state % 201 - 100
// after one LCG step, so values span the
// whole reported -100..100 range and sign
// ties are frequent. Each case is sorted by
// the canonical key (abs(x), x) -- absolute
// value ascending, ties to the smaller
// value -- and every output element x folds
// into the sink as check = (check * 131 +
// (x + 100)) % 1000000007. Generation is
// inside the timed region for every
// implementation. Prints "20000 cases:
// checksum N".
//

package main

import (
	"fmt"
	"sort"
)

func abs64(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func main() {
	state := int64(3667)
	var check int64
	for c := 0; c < 20000; c++ {
		nums := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			state = (state*1103515245 +
				12345) % 2147483648
			nums = append(nums,
				state%201-100)
		}
		sort.Slice(nums, func(i, j int) bool {
			ai, aj := abs64(nums[i]),
				abs64(nums[j])
			if ai != aj {
				return ai < aj
			}
			return nums[i] < nums[j]
		})
		for _, x := range nums {
			check = (check*131 + (x + 100)) %
				1000000007
		}
	}
	fmt.Printf("20000 cases: checksum %d\n",
		check)
}
