// LeetCode #3496 bench -- Go: the star arm
// (reverse thinking: total minus the minimum
// adjacent-pair sum, pair sums materialized) on 50
// random instances of n = 100000, values in
// -10000..=10000, from the LCG (seed 3496). n is
// even, so an adjacent pair survives; the total is
// a random walk of standard deviation ~1.8M
// against a minimum pair near -19000, so answers
// are large and sign-varying and the sink
// discriminates. Generation is inside the timed
// region. The checksum folds in each answer,
// residues folded back into range because answers
// can be negative.
package main

import "fmt"

func maxScore(nums []int64) int64 {
	var total int64
	for _, v := range nums {
		total += v
	}
	if len(nums)%2 == 1 {
		best := nums[0]
		for _, v := range nums {
			if v < best {
				best = v
			}
		}
		return total - best
	}
	pairs := make([]int64, 0, len(nums)-1)
	for i := 0; i+1 < len(nums); i++ {
		pairs = append(pairs, nums[i]+nums[i+1])
	}
	best := pairs[0]
	for _, v := range pairs {
		if v < best {
			best = v
		}
	}
	return total - best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3496
	var check int64
	for c := 0; c < 50; c++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums, nextRandom(&seed)*20001/32768-10000)
		}
		check = ((check*131 + maxScore(nums)) % 1000000007
			+ 1000000007) % 1000000007
	}
	fmt.Printf("50 random cases: checksum %d\n", check)
}
