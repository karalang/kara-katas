// LeetCode #3254 -- the length of the run of consecutive ascending
// values (each one more than the last) ending at each index; a window
// of size k ending at i has power nums[i] exactly when that run is at
// least k long, and -1 otherwise. O(n)
package main

import "fmt"

var seed int64 = 3254

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func resultsArray(nums []int64, k int64) []int64 {
	results := []int64{}
	run := int64(0)
	for i := range nums {
		if i > 0 && nums[i] == nums[i-1]+1 {
			run++
		} else {
			run = 1
		}
		if int64(i)+1 >= k {
			if run >= k {
				results = append(results, nums[i])
			} else {
				results = append(results, -1)
			}
		}
	}
	return results
}

func randomRuns(n int) []int64 {
	// n values from 1 to 100000 in runs: each value one more than the
	// last three times in four, and otherwise drawn afresh
	nums := []int64{1 + nextRandom()%100000}
	for len(nums) < n {
		last := nums[len(nums)-1]
		if nextRandom()%4 != 0 && last < 100000 {
			nums = append(nums, last+1)
		} else {
			nums = append(nums, 1+nextRandom()%100000)
		}
	}
	return nums
}

func main() {
	// 16000 arrays of 500 values in runs, the constraints' most, each with
	// k from 1 to 8, all drawn before any is answered
	type benchCase struct {
		nums []int64
		k    int64
	}
	cases := make([]benchCase, 0, 16000)
	for c := 0; c < 16000; c++ {
		nums := randomRuns(500)
		cases = append(cases, benchCase{nums, 1 + nextRandom()%8})
	}
	powered, check := int64(0), int64(0)
	for _, bc := range cases {
		for _, r := range resultsArray(bc.nums, bc.k) {
			if r >= 0 {
				powered++
			}
			check = (check*31 + r + 2) % 1000000007
		}
	}
	fmt.Printf("16000 arrays of 500 values: %d windows with a power, checksum %d\n", powered, check)
}
