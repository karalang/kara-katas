// LeetCode #2541 bench, Go: the ★ arm (one pass over the differences)
// over 40 cases of 100000 values, 10 passes.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 2541

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func minOperations(nums1, nums2 []int64, k int64) int64 {
	if k == 0 {
		if slices.Equal(nums1, nums2) {
			return 0
		}
		return -1
	}
	var up, down int64
	for i := range nums1 {
		d := nums1[i] - nums2[i]
		if d%k != 0 {
			return -1
		}
		if d > 0 {
			down += d / k
		} else {
			up += -d / k
		}
	}
	if up == down {
		return down
	}
	return -1
}

func main() {
	nums1 := make([][]int64, 40)
	nums2 := make([][]int64, 40)
	ks := make([]int64, 40)
	for c := range nums1 {
		k := wideRandom()%100000 + 1
		ks[c] = k
		nums1[c] = make([]int64, 100000)
		nums2[c] = make([]int64, 100000)
		var shift int64
		for i := range nums1[c] {
			target := wideRandom() % 400000000
			if i%2 == 0 {
				shift = nextRandom()%7 - 3
			} else {
				shift = -shift
			}
			nums1[c][i] = target + 3*k + shift*k
			nums2[c][i] = target + 3*k
		}
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % 40
		for i := int64(0); i < 40; i++ {
			c := (start + i) % 40
			check = (check*131 + minOperations(nums1[c], nums2[c], ks[c]) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 40 cases of 100000 values: checksum %d\n", check)
}
