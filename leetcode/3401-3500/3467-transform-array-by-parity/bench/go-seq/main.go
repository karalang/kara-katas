// LeetCode #3467 bench -- Go: the star arm (count the
// evens, fill with 0s, overwrite the tail with 1s) on
// 100 random arrays of n = 100000 from the LCG, values
// in 1..1000 -- scaled far beyond the n <= 100
// constraint so the work is measurable. The checksum
// folds in each output element.
package main

import "fmt"

func transformArray(nums []int64) []int64 {
	var evens int64
	for _, x := range nums {
		if x%2 == 0 {
			evens++
		}
	}
	out := make([]int64, len(nums))
	for i := evens; i < int64(len(nums)); i++ {
		out[i] = 1
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3467
	var check int64
	for c := 0; c < 100; c++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums, 1+nextRandom(&seed)%1000)
		}
		for _, v := range transformArray(nums) {
			check = (check*131 + v) % 1000000007
		}
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
