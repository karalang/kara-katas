// LeetCode #1874 bench -- Go: the star arm (sort ascending against
// descending, pair, sum) on 100 rounds of 20000 numbers from 1 to 100
// in each array, drawn from the LCG.
package main

import (
	"fmt"
	"sort"
)

func minProductSum(nums1, nums2 []int64) int64 {
	a := append([]int64(nil), nums1...)
	b := append([]int64(nil), nums2...)
	sort.Slice(a, func(i, j int) bool { return a[i] < a[j] })
	sort.Slice(b, func(i, j int) bool { return b[i] > b[j] })
	var total int64
	for i := range a {
		total += a[i] * b[i]
	}
	return total
}

func main() {
	var seed int64 = 1874
	var check int64
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return 1 + (seed/65536)%100
	}
	for round := 0; round < 100; round++ {
		a := make([]int64, 20000)
		for i := range a {
			a[i] = next()
		}
		b := make([]int64, 20000)
		for i := range b {
			b[i] = next()
		}
		got := minProductSum(a, b)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 rounds of 20000 numbers: checksum %d\n", check)
}
