// LeetCode #1385 bench -- Go: the ★ arm: arr2 sorted, then for each value
// of arr1 the first value of arr2 at or past x - d found by binary
// search; x counts when there is none or it lies past x + d.
package main

import (
	"fmt"
	"sort"
)

func findTheDistanceValue(arr1, arr2 []int32, d int32) int32 {
	sorted := make([]int32, len(arr2))
	copy(sorted, arr2)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	count := int32(0)
	for _, x := range arr1 {
		at := sort.Search(len(sorted), func(k int) bool { return sorted[k] >= x-d })
		if at == len(sorted) || sorted[at] > x+d {
			count++
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const n = 500
	seed := int64(1385)
	arr1 := make([]int32, n)
	arr2 := make([]int32, n)
	for i := 0; i < n; i++ {
		arr1[i] = int32(nextRandom(&seed)%2001 - 1000)
		arr2[i] = int32(nextRandom(&seed)%2001 - 1000)
	}
	check := int64(0)
	for round := 0; round < 40000; round++ {
		seed = (seed + check) % 2147483648
		i := nextRandom(&seed) % n
		arr1[i] = int32(nextRandom(&seed)%2001 - 1000)
		j := nextRandom(&seed) % n
		arr2[j] = int32(nextRandom(&seed)%2001 - 1000)
		d := nextRandom(&seed) % 101
		check = (check*131 + int64(findTheDistanceValue(arr1, arr2, int32(d)))) % 1000000007
	}
	fmt.Printf("40000 rounds over 500 by 500 values: checksum %d\n", check)
}
