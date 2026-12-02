// LeetCode #2563 bench, Go: the ★ arm (sort, then two binary searches
// over the numbers after each one) over 300 arrays of 2000 numbers, 10
// passes.
package main

import (
	"fmt"
	"slices"
	"sort"
)

var seed int64 = 2563

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func countFairPairs(nums []int64, lower, upper int64) int64 {
	sorted := slices.Clone(nums)
	slices.Sort(sorted)
	var count int64
	for i := range sorted {
		rest := sorted[i+1:]
		from := sort.Search(len(rest), func(k int) bool { return rest[k] >= lower-sorted[i] })
		to := sort.Search(len(rest), func(k int) bool { return rest[k] > upper-sorted[i] })
		count += int64(to - from)
	}
	return count
}

func main() {
	arrays := make([][]int64, 300)
	for a := range arrays {
		arrays[a] = make([]int64, 2000)
		for i := range arrays[a] {
			arrays[a][i] = wideRandom()%2000000001 - 1000000000
		}
	}
	n := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for a := range arrays {
			arrays[a][nextRandom()%2000] += pass
		}
		start := check % n
		for i := int64(0); i < n; i++ {
			a := wideRandom()%2000000001 - 1000000000
			b := wideRandom()%2000000001 - 1000000000
			v := countFairPairs(arrays[(start+i)%n], min(a, b), max(a, b))
			check = (check*31 + v + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 300 arrays of 2000 numbers: checksum %d\n", check)
}
