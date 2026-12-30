// Bench for LeetCode #3678: the star arm on
// 20000 cases generated in the loop. Each case
// is 100 elements -- the length ceiling -- with
// values in -100..100, the full value range,
// drawn one per element from the LCG seeded
// 3678, state = (state * 1103515245 + 12345) %
// 2147483648, value = -100 + (state / 65536) %
// 201. Each case runs the full star arm: the
// Set build, the sum, and the membership scan
// from max(1, floor(avg) + 1). Generation is
// inside the timed region for every
// implementation. The sink folds every answer
// as check = (check * 131 + ans) % 1000000007
// and prints "20000 cases: checksum N".
//


package main

import "fmt"

func smallestAbsentPositive(nums []int64) int64 {
	seen := make(map[int64]bool)
	var sum int64
	for _, x := range nums {
		seen[x] = true
		sum += x
	}
	// Floor division: Go truncates toward
	// zero, so step down when a negative
	// sum is not divisible by n.
	n := int64(len(nums))
	start := sum/n + 1
	if sum%n != 0 && sum < 0 {
		start--
	}
	candidate := start
	if candidate < 1 {
		candidate = 1
	}
	for seen[candidate] {
		candidate++
	}
	return candidate
}

func main() {
	state := int64(3678)
	var check int64
	for c := 0; c < 20000; c++ {
		nums := make([]int64, 0, 100)
		for i := 0; i < 100; i++ {
			state = (state*1103515245 + 12345) % 2147483648
			nums = append(nums, -100+(state/65536)%201)
		}
		ans := smallestAbsentPositive(nums)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
