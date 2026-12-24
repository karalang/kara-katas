// LeetCode #3512 bench -- Go: the star arm (one
// pass totalling the slice, then % k) on 2000
// random arrays of length 1000 (the constraint
// maximum) with values in 1..=1000 from the LCG
// (seed 3512); per case the 1000 values are
// drawn first and then k in 1..=100. Generation
// is inside the timed region. The checksum
// folds in every answer.
package main

import "fmt"

func minOperations(nums []int64, k int64) int64 {
	var total int64
	for _, x := range nums {
		total += x
	}
	return total % k
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3512
	var check int64
	for c := 0; c < 2000; c++ {
		nums := make([]int64, 1000)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%1000
		}
		k := 1 + nextRandom(&seed)%100
		check = (check*131 + minOperations(nums, k)) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
