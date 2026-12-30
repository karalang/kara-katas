// Bench for LeetCode #3674: the star arm on
// 20000 cases generated in the loop. Each case
// is 100 elements -- the length ceiling. The LCG
// seeded 3674 (state = (state * 1103515245 +
// 12345) % 2147483648) steps once per case and
// continues across cases. When (state / 65536)
// % 4 == 0 every element is the base value
// 1 + state % 100000, so the case already has
// all elements equal; otherwise element i is
// 1 + (state + 37 * i) % 100000, 100 distinct
// values in 1..100000, so the case needs the one
// operation -- 4915 of the 20000 cases are of the
// all-equal kind. Each case runs the full star
// arm: the smallest and largest elements are
// scanned for and compared. Generation is inside
// the timed region for every implementation. The
// sink folds every answer as check = (check *
// 131 + ans) % 1000000007 and prints "20000
// cases: checksum N".
//

package main

import "fmt"

func minOperations(nums []int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	lo := nums[0]
	for _, v := range nums {
		if v < lo {
			lo = v
		}
	}
	hi := nums[0]
	for _, v := range nums {
		if v > hi {
			hi = v
		}
	}
	if lo == hi {
		return 0
	}
	return 1
}

func main() {
	state := int64(3674)
	var check int64
	for c := 0; c < 20000; c++ {
		state = (state*1103515245 + 12345) % 2147483648
		base := 1 + state%100000
		equal := (state/65536)%4 == 0
		nums := make([]int64, 0, 100)
		for i := int64(0); i < 100; i++ {
			if equal {
				nums = append(nums, base)
			} else {
				nums = append(nums, 1+(state+37*i)%100000)
			}
		}
		ans := minOperations(nums)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
