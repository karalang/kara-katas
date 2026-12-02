// LeetCode #2962: Count Subarrays Where Max Element Appears at Least K
// Times -- Go mirror of maxk.kara (★): a sliding window over the whole
// array's maximum.
package main

import "fmt"

func countSubarrays(nums []int64, k int64) int64 {
	var top int64
	for _, x := range nums {
		if x > top {
			top = x
		}
	}
	var seen, count int64
	left := 0
	for right := range nums {
		if nums[right] == top {
			seen++
		}
		for seen >= k {
			if nums[left] == top {
				seen--
			}
			left++
		}
		count += int64(left)
	}
	return count
}

var seed int64 = 2962

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 2000, 5
	cases := make([][]int64, count)
	ks := make([]int64, count)
	for c := 0; c < count; c++ {
		cases[c] = make([]int64, 1000)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom()%50
		}
		ks[c] = 1 + nextRandom()%20
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + countSubarrays(cases[c], ks[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 1000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
