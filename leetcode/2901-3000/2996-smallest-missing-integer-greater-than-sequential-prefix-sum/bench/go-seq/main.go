// LeetCode #2996: Smallest Missing Integer Greater Than Sequential Prefix
// Sum -- the bench twin of missing.kara: the run summed, the numbers
// marked in a table of 51, and the first unmarked one from the sum up.
package main

import "fmt"

func missingInteger(nums []int64) int64 {
	sum := nums[0]
	i := 1
	for i < len(nums) && nums[i] == nums[i-1]+1 {
		sum += nums[i]
		i++
	}
	var seen [51]bool
	for _, x := range nums {
		seen[x] = true
	}
	x := sum
	for x <= 50 && seen[x] {
		x++
	}
	return x
}

var seed int64 = 2996

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 100000, int64(100)
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		start := 1 + nextRandom()%50
		length := 1 + nextRandom()%(51-start)
		nums := make([]int64, 0, 50)
		for v := start; v < start+length; v++ {
			nums = append(nums, v)
		}
		for len(nums) < 50 {
			nums = append(nums, 1+nextRandom()%50)
		}
		cases = append(cases, nums)
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + missingInteger(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 50 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
