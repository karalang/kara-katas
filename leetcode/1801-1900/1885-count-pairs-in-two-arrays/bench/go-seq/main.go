// LeetCode #1885: Count Pairs in Two Arrays -- the bench in Go: the same ★
// algorithm and workload as count_pairs.kara, the differences sorted by
// slices.Sort.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 1885

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func countPairs(nums1, nums2 []int64) int64 {
	d := make([]int64, len(nums1))
	for i := range nums1 {
		d[i] = nums1[i] - nums2[i]
	}
	slices.Sort(d)
	lo, hi := 0, len(d)-1
	var count int64
	for lo < hi {
		if d[lo]+d[hi] > 0 {
			count += int64(hi - lo)
			hi--
		} else {
			lo++
		}
	}
	return count
}

func main() {
	a := make([][]int64, 20)
	b := make([][]int64, 20)
	for k := 0; k < 20; k++ {
		a[k] = make([]int64, 100000)
		for i := range a[k] {
			a[k][i] = 1 + nextRandom()%100000
		}
		b[k] = make([]int64, 100000)
		for i := range b[k] {
			b[k][i] = 1 + nextRandom()%100000
		}
	}
	var check int64
	for call := int64(0); call < 200; call++ {
		k := (check*7 + call) % 20
		check = (check*31 + countPairs(a[k], b[k])) % 1000000007
	}
	fmt.Printf("200 calls: checksum %d\n", check)
}
