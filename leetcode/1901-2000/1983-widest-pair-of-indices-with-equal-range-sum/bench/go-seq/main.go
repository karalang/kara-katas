// LeetCode #1983 bench -- Go: the star arm (prefix difference, first occurrence in a map) on
// 100 rounds of 50000-element biased binary pairs from the LCG:
// each step's difference is +1 twice as often as -1, so the prefix
// difference drifts and visits O(n) distinct values -- a fair-coin
// pair would keep it within O(sqrt(n)) values and the map would
// stay tiny, measuring hits on a handful of keys instead of
// first-occurrence inserts and probes over a growing map.
package main

import "fmt"

func widestPairEqualRangeSum(nums1 []int64, nums2 []int64) int64 {
	first := make(map[int64]int64)
	first[0] = -1
	var diff int64
	var best int64
	for i := 0; i < len(nums1); i++ {
		diff += nums1[i] - nums2[i]
		if j, ok := first[diff]; ok {
			if int64(i)-j > best {
				best = int64(i) - j
			}
		} else {
			first[diff] = int64(i)
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func benchCase(seed *int64, n int64) ([]int64, []int64) {
	nums1 := make([]int64, 0, n)
	nums2 := make([]int64, 0, n)
	for i := int64(0); i < n; i++ {
		if nextRandom(seed)%3 == 0 {
			nums1 = append(nums1, 0)
			nums2 = append(nums2, 1)
		} else {
			nums1 = append(nums1, 1)
			nums2 = append(nums2, 0)
		}
	}
	return nums1, nums2
}

func main() {
	var seed int64 = 1983
	var check int64
	for round := 0; round < 100; round++ {
		nums1, nums2 := benchCase(&seed, 50000)
		got := widestPairEqualRangeSum(nums1, nums2)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 rounds of 50000 biased pairs: checksum %d\n", check)
}
