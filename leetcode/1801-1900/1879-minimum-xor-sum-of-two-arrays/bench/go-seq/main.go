// LeetCode #1879: Minimum XOR Sum of Two Arrays -- the bench in Go: the same
// ★ algorithm and workload as minimum_xor_sum.kara.
package main

import (
	"fmt"
	"math"
	"math/bits"
)

var seed int64 = 1879

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minimumXorSum(nums1, nums2 []int64) int64 {
	n := len(nums1)
	full := 1 << n
	best := make([]int64, full)
	for mask := range best {
		best[mask] = math.MaxInt64
	}
	best[0] = 0
	for mask := 1; mask < full; mask++ {
		i := bits.OnesCount(uint(mask)) - 1
		for j := 0; j < n; j++ {
			if mask&(1<<j) != 0 {
				best[mask] = min(best[mask], best[mask^(1<<j)]+(nums1[i]^nums2[j]))
			}
		}
	}
	return best[full-1]
}

func main() {
	lefts := make([][]int64, 50)
	rights := make([][]int64, 50)
	for k := 0; k < 50; k++ {
		lefts[k] = make([]int64, 14)
		rights[k] = make([]int64, 14)
		for i := 0; i < 14; i++ {
			lefts[k][i] = nextRandom() % 10000001
			rights[k][i] = nextRandom() % 10000001
		}
	}
	var check int64
	for call := int64(0); call < 400; call++ {
		k := (check*7 + call) % 50
		check = (check*31 + minimumXorSum(lefts[k], rights[k])) % 1000000007
	}
	fmt.Printf("400 calls: checksum %d\n", check)
}
