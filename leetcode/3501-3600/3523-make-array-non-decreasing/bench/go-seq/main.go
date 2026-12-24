// LeetCode #3523 bench -- Go: the star
// arm (one pass carrying the running
// maximum, counting prefix records) on
// 100 arrays of length 200000 (the
// constraint maximum) with values in
// 1..=200000 from the LCG (seed 3523).
// Generation is inside the timed region.
// The checksum folds in each array's
// answer.
package main

import "fmt"

func makeNonDecreasing(nums []int64) int64 {
	var best int64
	var count int64
	for _, x := range nums {
		if x >= best {
			best = x
			count++
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3523
	var check int64
	for c := 0; c < 100; c++ {
		nums := make([]int64, 200000)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%200000
		}
		check = (check*131 + makeNonDecreasing(nums)) % 1000000007
	}
	fmt.Printf("100 arrays: checksum %d\n", check)
}
