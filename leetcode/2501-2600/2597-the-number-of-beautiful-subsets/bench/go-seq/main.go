// LeetCode #2597: The Number of Beautiful Subsets -- the ★ arm in Go,
// benched: the same workload as beautiful.kara. Go has no ordered map,
// so the numbers are sorted by (remainder mod k, value) and each run of
// one remainder walked in order of value, as in the C version.
package main

import (
	"fmt"
	"sort"
)

func beautifulSubsets(nums []int64, k int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool {
		ra, rb := sorted[a]%k, sorted[b]%k
		if ra != rb {
			return ra < rb
		}
		return sorted[a] < sorted[b]
	})
	product := int64(1)
	n := len(sorted)
	for i := 0; i < n; {
		rem := sorted[i] % k
		left, taken, last := int64(1), int64(0), int64(-1)
		for i < n && sorted[i]%k == rem {
			value, copies := sorted[i], int64(0)
			for i < n && sorted[i] == value {
				copies++
				i++
			}
			ways := int64(1)<<copies - 1
			newLeft := left + taken
			newTaken := (left + taken) * ways
			if last >= 0 && value-last == k {
				newTaken = left * ways
			}
			left, taken, last = newLeft, newTaken, value
		}
		product *= left + taken
	}
	return product - 1
}

var seed int64 = 2597

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	nums := make([]int64, 18)
	for i := range nums {
		nums[i] = nextRandom()%30 + 1
	}
	var check int64
	for pass := int64(0); pass < 2000000; pass++ {
		i := nextRandom() % 18
		nums[i] = nextRandom()%30 + 1
		k := nextRandom()%5 + 1
		check = (check*31 + beautifulSubsets(nums, k) + pass) % 1000000007
	}
	fmt.Printf("2000000 passes over 18 numbers: checksum %d\n", check)
}
