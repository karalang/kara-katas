// LeetCode #3255 -- a sliding count of the neighbour pairs inside the
// window that step up by exactly one; the window has a power, its last
// value, when all k - 1 of its pairs do. Each step of the window adds
// the pair at its right end and drops the pair at its left. O(n)
package main

import "fmt"

var seed int64 = 3255

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func resultsArray(nums []int64, k int64) []int64 {
	n := int64(len(nums))
	step := func(j int64) int64 {
		if nums[j] == nums[j-1]+1 {
			return 1
		}
		return 0
	}
	// the pairs (j - 1, j) for j in 1 .. k, the first window's
	good := int64(0)
	for j := int64(1); j < k; j++ {
		good += step(j)
	}
	results := make([]int64, 0, n-k+1)
	if good == k-1 {
		results = append(results, nums[k-1])
	} else {
		results = append(results, -1)
	}
	for end := k; end < n; end++ {
		good += step(end)
		good -= step(end - k + 1)
		if good == k-1 {
			results = append(results, nums[end])
		} else {
			results = append(results, -1)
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
	// 64 arrays of 100000 values in runs, the constraints' most, each with
	// k from 1 to 8, all drawn before any is answered
	type benchCase struct {
		nums []int64
		k    int64
	}
	cases := make([]benchCase, 0, 64)
	for c := 0; c < 64; c++ {
		nums := randomRuns(100000)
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
	fmt.Printf("64 arrays of 100000 values: %d windows with a power, checksum %d\n", powered, check)
}
