// LeetCode #3005: Count Elements With Maximum Frequency -- the bench twin
// of frequency.kara: each value's count in a table of 101, then the
// highest count, and every count that reaches it added up.
package main

import "fmt"

func maxFrequencyElements(nums []int64) int64 {
	var count [101]int64
	for _, x := range nums {
		count[x]++
	}
	top := count[0]
	for _, c := range count[1:] {
		if c > top {
			top = c
		}
	}
	total := int64(0)
	for _, c := range count {
		if c == top {
			total += c
		}
	}
	return total
}

var seed int64 = 3005

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 100000, int64(5)
	tops := []int64{3, 10, 100}
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		top := tops[nextRandom()%3]
		nums := make([]int64, 100)
		for i := range nums {
			nums[i] = 1 + nextRandom()%top
		}
		cases = append(cases, nums)
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + maxFrequencyElements(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 100 values, %d rounds: checksum %d\n", count, rounds, check)
}
