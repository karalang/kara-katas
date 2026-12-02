// LeetCode #2934: Minimum Operations to Maximize Last Elements in Arrays
// -- the bench's Go mirror (see ../ops.kara).
package main

import "fmt"

var seed int64 = 2934

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

// the swaps that fit every index under a and b, and whether they can
func swapsUnder(nums1, nums2 []int64, a, b int64) (int64, bool) {
	var swaps int64
	for i := 0; i < len(nums1)-1; i++ {
		if nums1[i] <= a && nums2[i] <= b {
			continue
		}
		if nums2[i] <= a && nums1[i] <= b {
			swaps++
		} else {
			return 0, false
		}
	}
	return swaps, true
}

func minOperations(nums1, nums2 []int64) int64 {
	n := len(nums1)
	kept, keptOK := swapsUnder(nums1, nums2, nums1[n-1], nums2[n-1])
	swapped, swappedOK := swapsUnder(nums1, nums2, nums2[n-1], nums1[n-1])
	swapped++
	switch {
	case keptOK && swappedOK:
		return min(kept, swapped)
	case keptOK:
		return kept
	case swappedOK:
		return swapped
	}
	return -1
}

func main() {
	const count, rounds = 4000, 8
	type pair struct{ a, b []int64 }
	draw := func() []int64 {
		nums := make([]int64, 1000)
		for i := range nums {
			hi := nextRandom()
			nums[i] = 1 + (hi*32768+nextRandom())%999999000
		}
		return nums
	}
	cases := make([]pair, count)
	for c := range cases {
		a := draw()
		b := draw()
		a[999] = 999999000 + nextRandom()%1000
		b[999] = 999999000 + nextRandom()%1000
		cases[c] = pair{a, b}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, p := range cases {
			check = (check*31 + minOperations(p.a, p.b) + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d pairs of 1000, %d rounds: checksum %d\n", count, rounds, check)
}
