// Bench for LeetCode #3708: the star arm
// on 20000 cases generated in the loop.
// The LCG seeded 3708 -- state = (state
// * 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continues
// across cases, and each case builds an
// array of length 500 planting Fibonacci
// extensions: at each position i >= 2,
// if draw % 3 == 0 and the sum of the
// previous two is at most 10^9, that sum
// is appended, otherwise a fresh value
// 1 + (draw / 3) % 6 in 1..6 is appended,
// so values stay within the constraints
// and answers run from 5 to 16. Each
// case runs the star arm: one scan
// keeping the current run length,
// extending on a matching triple and
// resetting to 2 otherwise; generation
// is inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007, and prints "20000 cases:
// checksum N".
//

package main

import "fmt"

func longestFibonacciSubarray(nums []int64) int64 {
	if len(nums) < 2 {
		return int64(len(nums))
	}
	cur := int64(2)
	best := int64(2)
	for i := 2; i < len(nums); i++ {
		if nums[i] == nums[i-1]+nums[i-2] {
			cur += 1
		} else {
			cur = 2
		}
		if cur > best {
			best = cur
		}
	}
	return best
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3708)
	var check int64
	for c := 0; c < 20000; c++ {
		var nums []int64
		for i := 0; i < 500; i++ {
			draw := nextRandom(&state)
			if i >= 2 && draw%3 == 0 &&
				nums[i-1]+nums[i-2] <= 1000000000 {
				nums = append(nums, nums[i-1]+nums[i-2])
			} else {
				nums = append(nums, 1+(draw/3)%6)
			}
		}
		check = fold(check, longestFibonacciSubarray(nums))
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
