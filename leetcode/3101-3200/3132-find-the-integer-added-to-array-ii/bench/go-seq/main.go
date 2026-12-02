// LeetCode #3132 -- the ★ arm in Go: both sorted, the candidates
// b[0] - a[i] tried from i = 2 down, each checked in one two-pointer walk.
package main

import (
	"fmt"
	"slices"
)

func fits(a, b []int64, x int64) bool {
	j := 0
	skipped := 0
	for _, v := range a {
		if j < len(b) && v+x == b[j] {
			j++
		} else {
			skipped++
			if skipped > 2 {
				return false
			}
		}
	}
	return j == len(b)
}

func minimumAddedInteger(nums1, nums2 []int64) int64 {
	a := slices.Clone(nums1)
	b := slices.Clone(nums2)
	slices.Sort(a)
	slices.Sort(b)
	for i := 2; i >= 0; i-- {
		x := b[0] - a[i]
		if fits(a, b, x) {
			return x
		}
	}
	panic("no x fits")
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count, n := 3, int64(1000000)
	seed := int64(3132)
	type pair struct{ nums1, nums2 []int64 }
	pairs := make([]pair, 0, count)
	for p := 0; p < count; p++ {
		nums1 := make([]int64, n)
		for i := range nums1 {
			nums1[i] = nextRandom(&seed) % 1001
		}
		first := nextRandom(&seed) % n
		second := (first + 1 + nextRandom(&seed)%(n-1)) % n
		x := nextRandom(&seed)%1001 - 500
		nums2 := make([]int64, 0, n-2)
		for i := n - 1; i >= 0; i-- {
			if i != first && i != second {
				nums2 = append(nums2, nums1[i]+x)
			}
		}
		pairs = append(pairs, pair{nums1, nums2})
	}
	check := int64(0)
	for r := 0; r < 2; r++ {
		for _, p := range pairs {
			check = ((check*31+minimumAddedInteger(p.nums1, p.nums2))%1000000007 + 1000000007) % 1000000007
		}
	}
	fmt.Printf("%d pairs of %d values, 2 rounds: checksum %d\n", count, n, check)
}
