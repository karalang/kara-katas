// LeetCode #3162 -- the ★ arm in Go: every pair tried, good when
// nums1[i] is a multiple of nums2[j] k.
package main

import "fmt"

func numberOfPairs(nums1, nums2 []int64, k int64) int64 {
	var good int64
	for _, a := range nums1 {
		for _, b := range nums2 {
			if a%(b*k) == 0 {
				good++
			}
		}
	}
	return good
}

var seed int64 = 3162

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	type kase struct {
		nums1, nums2 []int64
		k            int64
	}
	cases := make([]kase, 40000)
	for c := range cases {
		nums1 := make([]int64, 50)
		for i := range nums1 {
			nums1[i] = 1 + nextRandom()%50
		}
		nums2 := make([]int64, 50)
		for i := range nums2 {
			nums2[i] = 1 + nextRandom()%50
		}
		cases[c] = kase{nums1, nums2, 1 + nextRandom()%4}
	}
	var total, check int64
	for _, cs := range cases {
		pairs := numberOfPairs(cs.nums1, cs.nums2, cs.k)
		total += pairs
		check = (check*31 + pairs) % 1000000007
	}
	fmt.Printf("40000 cases of 50 and 50 values: %d good pairs, checksum %d\n", total, check)
}
