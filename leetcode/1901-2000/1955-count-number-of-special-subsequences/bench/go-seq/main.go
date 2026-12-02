// LeetCode #1955 bench: ten lists of 10^5 values built once, five of
// random 0s, 1s and 2s and five of runs of 1 to 20 of each in turn, then 500
// calls of the ★ arm, each on the list the checksum so far picks.

package main

import "fmt"

const MOD = 1000000007

func countSpecialSubsequences(nums []int64) int64 {
	// `zeros` counts the subsequences of zeros alone, `ones` those of zeros
	// then ones, `twos` the special ones
	var zeros, ones, twos int64
	for _, x := range nums {
		if x == 0 {
			zeros = (2*zeros + 1) % MOD
		} else if x == 1 {
			ones = (2*ones + zeros) % MOD
		} else {
			twos = (2*twos + ones) % MOD
		}
	}
	return twos
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1955)
	lists := make([][]int64, 0, 10)
	for k := 0; k < 10; k++ {
		nums := make([]int64, 0, 100000)
		stage := int64(0)
		for len(nums) < 100000 {
			if k%2 == 0 {
				nums = append(nums, nextRandom(&seed)%3)
			} else {
				run := 1 + nextRandom(&seed)%20
				for r := int64(0); r < run; r++ {
					if len(nums) < 100000 {
						nums = append(nums, stage)
					}
				}
				stage = (stage + 1) % 3
			}
		}
		lists = append(lists, nums)
	}
	check := int64(0)
	for c := 0; c < 500; c++ {
		check = (check*31 + countSpecialSubsequences(lists[check%10])) % 1000000007
	}
	fmt.Printf("500 calls: checksum %d\n", check)
}
