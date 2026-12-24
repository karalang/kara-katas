// LeetCode #3410 bench -- Go: the star arm (one
// prefix sweep with an adjusted minimum prefix,
// `modified_min` the minimum over seen negative values
// of count * x plus the smallest adjusted prefix) on
// 40 queries from the LCG, each of length 100000 (the
// constraint maximum) with values in -100..100, so about
// half the elements are negative candidates whose
// per-value state is updated. The checksum folds in
// each answer.
package main

import "fmt"

func maxSubarraySum(nums []int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	ans := nums[0]
	for _, v := range nums {
		if v > ans {
			ans = v
		}
	}
	var prefix, minPrefix, modifiedMin int64
	seen := make(map[int64][2]int64)
	for _, num := range nums {
		prefix += num
		if prefix-modifiedMin > ans {
			ans = prefix - modifiedMin
		}
		if num < 0 {
			state := seen[num]
			count := state[0] + 1
			stored := state[1]
			if minPrefix < stored {
				stored = minPrefix
			}
			stored += num
			if count*num < modifiedMin {
				modifiedMin = count * num
			}
			if stored < modifiedMin {
				modifiedMin = stored
			}
			seen[num] = [2]int64{count, stored}
		}
		if prefix < minPrefix {
			minPrefix = prefix
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3410
	var check int64
	for q := 0; q < 40; q++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = -100 + nextRandom(&seed)%201
		}
		check = (check*131 + maxSubarraySum(nums)) % 1000000007
		if check < 0 {
			check += 1000000007
		}
	}
	fmt.Printf("40 queries: checksum %d\n", check)
}
