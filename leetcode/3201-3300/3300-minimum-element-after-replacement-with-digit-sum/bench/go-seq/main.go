// LeetCode #3300 -- the bench, in Go, the same as digits.kara: each
// value replaced by the sum of its digits, taken off the end with % 10
// and / 10, and the least of those kept.
package main

import "fmt"

func digitSum(value int64) int64 {
	rest := value
	var sum int64
	for rest > 0 {
		sum += rest % 10
		rest /= 10
	}
	return sum
}

func minElement(nums []int64) int64 {
	least := digitSum(nums[0])
	for _, x := range nums[1:] {
		least = min(least, digitSum(x))
	}
	return least
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 2000 arrays of 100 values, the constraints' most, from 1 to 10000,
	// all drawn before any is answered, then answered 60 times over
	seed = 3300
	cases := make([][]int64, 0, 2000)
	for c := 0; c < 2000; c++ {
		nums := make([]int64, 100)
		for i := range nums {
			nums[i] = 1 + nextRandom()%10000
		}
		cases = append(cases, nums)
	}
	var total, check int64
	for round := 0; round < 60; round++ {
		for _, nums := range cases {
			least := minElement(nums)
			total += least
			check = (check*31 + least) % 1000000007
		}
	}
	fmt.Printf("2000 arrays of 100 values, 60 rounds: least sum %d, checksum %d\n", total, check)
}
