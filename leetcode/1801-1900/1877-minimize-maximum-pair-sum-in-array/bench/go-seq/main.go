// LeetCode #1877: Minimize Maximum Pair Sum in Array -- the bench in Go: the
// same ★ algorithm and workload as min_pair_sum.kara.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 1877

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minPairSum(nums []int64) int64 {
	sorted := slices.Clone(nums)
	slices.Sort(sorted)
	n := len(sorted)
	var most int64
	for i := 0; i < n/2; i++ {
		most = max(most, sorted[i]+sorted[n-1-i])
	}
	return most
}

func main() {
	lists := make([][]int64, 200)
	for k := range lists {
		lists[k] = make([]int64, 10000)
		for i := range lists[k] {
			lists[k][i] = 1 + nextRandom()%100000
		}
	}
	var check int64
	for call := int64(0); call < 1000; call++ {
		most := minPairSum(lists[(check*7+call)%200])
		check = (check*31 + most) % 1000000007
	}
	fmt.Printf("1000 calls: checksum %d\n", check)
}
