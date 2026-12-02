// LeetCode #2913: Subarrays Distinct Element Sum of Squares I -- the
// bench's Go mirror (see ../counts.kara).
package main

import "fmt"

var seed int64 = 2913

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func sumCounts(nums []int64) int64 {
	n := len(nums)
	var total int64
	for i := 0; i < n; i++ {
		var seen [101]bool
		var distinct int64
		for j := i; j < n; j++ {
			if !seen[nums[j]] {
				seen[nums[j]] = true
				distinct++
			}
			total += distinct * distinct
		}
	}
	return total
}

func main() {
	const count, rounds, n = 15000, 2, 100
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		top := 1 + nextRandom()%100
		nums := make([]int64, n)
		for i := range nums {
			nums[i] = 1 + nextRandom()%top
		}
		cases = append(cases, nums)
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			sum := sumCounts(nums)
			total += sum
			check = (check*31 + sum + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: sums total %d, checksum %d\n", count, n, rounds, total, check)
}
