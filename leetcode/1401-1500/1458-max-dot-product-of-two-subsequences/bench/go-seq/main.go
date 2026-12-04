// LeetCode #1458 bench in Go: the ★ arm (the table of the best dot product
// over each pair of prefixes, filled row by row) on the same 200 pairs of
// 500 values.
package main

import (
	"fmt"
	"math"
)

func maxDotProduct(nums1, nums2 []int32) int32 {
	n, m := len(nums1), len(nums2)
	best := make([][]int32, n+1)
	for i := range best {
		best[i] = make([]int32, m+1)
		for j := range best[i] {
			best[i][j] = math.MinInt32
		}
	}
	for i := 1; i <= n; i++ {
		for j := 1; j <= m; j++ {
			pair := nums1[i-1] * nums2[j-1]
			with := pair + max(best[i-1][j-1], 0)
			best[i][j] = max(with, best[i-1][j], best[i][j-1])
		}
	}
	return best[n][m]
}

var seed int64 = 1458

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	as := make([][]int32, 200)
	bs := make([][]int32, 200)
	for p := 0; p < 200; p++ {
		as[p] = make([]int32, 500)
		for k := range as[p] {
			as[p][k] = int32(nextRandom()%2001 - 1000)
		}
		bs[p] = make([]int32, 500)
		for k := range bs[p] {
			bs[p][k] = int32(nextRandom()%2001 - 1000)
		}
	}
	var check int64
	for p := 0; p < 200; p++ {
		a := append([]int32(nil), as[p]...)
		a[check%500] = int32(check%2001 - 1000)
		best := int64(maxDotProduct(a, bs[p]))
		check = (check*31 + best + 1000000000) % 1000000007
	}
	fmt.Printf("200 pairs of 500 values: checksum %d\n", check)
}
