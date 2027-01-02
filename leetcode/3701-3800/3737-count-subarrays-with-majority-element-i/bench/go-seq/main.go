// Bench for LeetCode #3737: the star
// arm on 1000 cases generated in the
// loop, each nums of length 1000 (the
// constraint cap) with values drawn as
// 2, 2, 1, 3 uniformly, so target 2 is
// half the draws and the prefix sums
// wander around 0, from the LCG seeded
// 3737 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Generation is inside the timed region
// for every implementation. The sink
// folds each answer with fold(check,
// ans), fold(c, v) = (c * 131 + v) %
// 1000000007, and prints "1000 cases:
// checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func bitAdd(bit []int64, idx int) {
	for i := idx; i < len(bit); i += i & -i {
		bit[i]++
	}
}

func bitSum(bit []int64, idx int) int64 {
	var total int64
	for i := idx; i > 0; i -= i & -i {
		total += bit[i]
	}
	return total
}

func countSubarraysWithMajorityElementI(nums []int64, target int64) int64 {
	n := len(nums)
	bit := make([]int64, 2*n+4)
	offset := n + 1
	pref := 0
	var ans int64
	bitAdd(bit, pref+offset)
	for _, x := range nums {
		if x == target {
			pref++
		} else {
			pref--
		}
		ans += bitSum(bit, pref+offset-1)
		bitAdd(bit, pref+offset)
	}
	return ans
}

func main() {
	var seed int64 = 3737
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64
	for c := 0; c < 1000; c++ {
		nums := make([]int64, 0, 1000)
		for i := 0; i < 1000; i++ {
			k := next() % 4
			if k < 2 {
				nums = append(nums, 2)
			} else if k == 2 {
				nums = append(nums, 1)
			} else {
				nums = append(nums, 3)
			}
		}
		ans := countSubarraysWithMajorityElementI(nums, 2)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("1000 cases: checksum %d\n", check)
}
