// LeetCode #3424 bench -- Go: the star arm (the
// in-place sum against k plus the sorted sum) on
// 100 queries from the LCG, each two arrays of
// 20000 values in -100000..100000 with k drawn
// first per query as (draw % 2001) * 1000000, so
// both regimes occur. The checksum folds in each
// answer. Generation is inside the timed region.
package main

import (
	"fmt"
	"sort"
)

func minCost(arr []int64, brr []int64, k int64) int64 {
	var inplace int64
	for i := range arr {
		d := arr[i] - brr[i]
		if d < 0 {
			d = -d
		}
		inplace += d
	}
	a := append([]int64(nil), arr...)
	b := append([]int64(nil), brr...)
	sort.Slice(a, func(i, j int) bool { return a[i] < a[j] })
	sort.Slice(b, func(i, j int) bool { return b[i] < b[j] })
	var sorted int64
	for i := range a {
		d := a[i] - b[i]
		if d < 0 {
			d = -d
		}
		sorted += d
	}
	if inplace < k+sorted {
		return inplace
	}
	return k + sorted
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3424
	var check int64
	for q := 0; q < 100; q++ {
		k := (nextRandom(&seed) % 2001) * 1000000
		arr := make([]int64, 0, 20000)
		for v := 0; v < 20000; v++ {
			arr = append(arr, nextRandom(&seed)%200001-100000)
		}
		brr := make([]int64, 0, 20000)
		for v := 0; v < 20000; v++ {
			brr = append(brr, nextRandom(&seed)%200001-100000)
		}
		got := minCost(arr, brr, k)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 queries: checksum %d\n", check)
}
