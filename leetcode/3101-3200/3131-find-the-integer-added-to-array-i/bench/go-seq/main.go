// LeetCode #3131 -- the ★ arm in Go: x is the smallest of nums2 less the
// smallest of nums1.
package main

import "fmt"

func smallest(v []int64) int64 {
	best := v[0]
	for _, x := range v[1:] {
		if x < best {
			best = x
		}
	}
	return best
}

func addedInteger(nums1, nums2 []int64) int64 {
	return smallest(nums2) - smallest(nums1)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count, n := 4, 1000000
	seed := int64(3131)
	type pair struct{ nums1, nums2 []int64 }
	pairs := make([]pair, 0, count)
	for p := 0; p < count; p++ {
		nums1 := make([]int64, n)
		for i := range nums1 {
			nums1[i] = nextRandom(&seed) % 1001
		}
		x := nextRandom(&seed)%1001 - 500
		nums2 := make([]int64, n)
		for i := range nums2 {
			nums2[i] = nums1[n-1-i] + x
		}
		pairs = append(pairs, pair{nums1, nums2})
	}
	check := int64(0)
	for r := 0; r < 25; r++ {
		for _, p := range pairs {
			check = ((check*31+addedInteger(p.nums1, p.nums2))%1000000007 + 1000000007) % 1000000007
		}
	}
	fmt.Printf("%d pairs of %d values, 25 rounds: checksum %d\n", count, n, check)
}
