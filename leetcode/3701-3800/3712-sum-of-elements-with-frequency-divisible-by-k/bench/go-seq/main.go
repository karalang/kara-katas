// Bench for LeetCode #3712: the star arm
// on 2000 cases generated in the loop, each
// 2000 values uniform in 1..100 and a k in
// 1..10 drawn after the values, from the
// LCG seeded 3712 (state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536), continuing across cases.
// Each case counts frequencies in a hash
// map and sums value * freq over
// frequencies divisible by k; generation
// is inside the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "2000 cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func sumDivisibleByK(nums []int64, k int64) int64 {
	if k <= 0 {
		return 0
	}
	counts := make(map[int64]int64)
	for _, x := range nums {
		counts[x]++
	}
	var ans int64 = 0
	for value, freq := range counts {
		if freq%k == 0 {
			ans += value * freq
		}
	}
	return ans
}

func main() {
	var seed int64 = 3712
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 2000; c++ {
		nums := make([]int64, 0, 2000)
		for t := 0; t < 2000; t++ {
			nums = append(nums, 1+next()%100)
		}
		k := 1 + next()%10
		check = (check*131 + sumDivisibleByK(nums, k)) % 1000000007
	}
	fmt.Printf("2000 cases: checksum %d\n", check)
}
