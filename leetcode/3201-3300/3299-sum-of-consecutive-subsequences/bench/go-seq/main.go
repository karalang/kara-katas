// LeetCode #3299 -- the bench, in Go, the same as consecutive.kara: for
// each direction, how many runs so far end at each value and the sum of
// their values; a new x extends every run ending at x - step and starts
// one of its own, and the single values, runs both ways, are taken off
// once.
package main

import "fmt"

const mod = 1000000007

func getSum(nums []int64) int64 {
	top := nums[0]
	for _, x := range nums {
		top = max(top, x)
	}
	var total int64
	for _, step := range []int64{1, -1} {
		count := make([]int64, top+2)
		sum := make([]int64, top+2)
		for _, x := range nums {
			runs := (count[x-step] + 1) % mod
			value := (sum[x-step] + x*runs) % mod
			count[x] = (count[x] + runs) % mod
			sum[x] = (sum[x] + value) % mod
			total = (total + value) % mod
		}
	}
	for _, x := range nums {
		total = (total - x%mod + mod) % mod
	}
	return total
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	// 30 arrays of 100000 values, the constraints' most, from 1 to 1000,
	// all drawn before any is answered
	seed = 3299
	cases := make([][]int64, 0, 30)
	for c := 0; c < 30; c++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = 1 + nextRandom()%1000
		}
		cases = append(cases, nums)
	}
	var total, check int64
	for _, nums := range cases {
		value := getSum(nums)
		total += value
		check = (check*31 + value) % 1000000007
	}
	fmt.Printf("30 arrays of 100000 values: value sum %d, checksum %d\n", total, check)
}
