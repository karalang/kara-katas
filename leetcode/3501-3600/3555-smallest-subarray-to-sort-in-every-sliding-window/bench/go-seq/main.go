// LeetCode #3555 bench -- Go: the
// star arm (prefix-max and
// suffix-min boundary scans per
// window, answer the first-to-last
// unsettled span or 0) on 30 arrays
// of n = 1000 with k = 500, generated
// in the loop from the LCG (seed
// 3555), values in 1..1000000.
// Generation is inside the timed
// region. The checksum folds in
// every window answer as check =
// (check * 131 + got + 1) %
// 1000000007.

package main

import "fmt"

func minSubarraySort(nums []int64,
	k int64) []int64 {
	answer := []int64{}
	if k < 1 || k > int64(len(nums)) {
		return answer
	}
	for s := int64(0);
		s < int64(len(nums))-k+1; s++ {
		window := nums[s : s+k]
		prefixMax := make([]int64, k)
		suffixMin := make([]int64, k)
		for i := int64(0); i < k; i++ {
			if i == 0 {
				prefixMax[i] = window[i]
			} else if prefixMax[i-1] >
				window[i] {
				prefixMax[i] =
					prefixMax[i-1]
			} else {
				prefixMax[i] = window[i]
			}
		}
		for i := k - 1; i >= 0; i-- {
			if i == k-1 {
				suffixMin[i] = window[i]
			} else if suffixMin[i+1] <
				window[i] {
				suffixMin[i] =
					suffixMin[i+1]
			} else {
				suffixMin[i] = window[i]
			}
		}
		var first int64 = -1
		var last int64 = -1
		for i := int64(0); i < k; i++ {
			unsettled := (i > 0 &&
				prefixMax[i-1] >
					window[i]) ||
				(i+1 < k &&
					suffixMin[i+1] <
						window[i])
			if unsettled {
				if first < 0 {
					first = i
				}
				last = i
			}
		}
		if first < 0 {
			answer = append(answer, 0)
		} else {
			answer = append(answer,
				last-first+1)
		}
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var n int64 = 1000
	var k int64 = 500
	var seed int64 = 3555
	var check int64
	for c := 0; c < 30; c++ {
		nums := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+
				nextRandom(&seed)%1000000)
		}
		answer := minSubarraySort(nums, k)
		for _, got := range answer {
			check = (check*131 + got + 1) %
				1000000007
		}
	}
	fmt.Printf("30 cases: checksum %d\n",
		check)
}
