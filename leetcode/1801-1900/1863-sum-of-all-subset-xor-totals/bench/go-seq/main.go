// LeetCode #1863: Sum of All Subset XOR Totals -- the bench in Go: the same
// ★ algorithm and workload as subset_xor_sum.kara.
package main

import "fmt"

var seed int64 = 1863

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func subsetXorSum(nums []int64) int64 {
	var any int64
	for _, x := range nums {
		any |= x
	}
	return any << (len(nums) - 1)
}

func main() {
	lists := make([][]int64, 0, 1000)
	for i := 0; i < 1000; i++ {
		n := 1 + nextRandom()%12
		v := make([]int64, n)
		for j := range v {
			v[j] = 1 + nextRandom()%20
		}
		lists = append(lists, v)
	}
	var check int64
	for call := int64(0); call < 20000000; call++ {
		check = (check*31 + subsetXorSum(lists[(check*7+call)%1000])) % 1000000007
	}
	fmt.Printf("20000000 calls: checksum %d\n", check)
}
