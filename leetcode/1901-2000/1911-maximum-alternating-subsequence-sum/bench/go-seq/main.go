// LeetCode #1911: Maximum Alternating Subsequence Sum --
// the bench in Go: the ★ arm over 1000 calls, as max_alternating_sum.kara.
package main

import "fmt"

func maxAlternatingSum(nums []int64) int64 {
	var even, odd int64
	for _, x := range nums {
		nextEven := max(even, odd+x)
		nextOdd := max(odd, even-x)
		even = nextEven
		odd = nextOdd
	}
	return even
}

var seed int64 = 1911

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 20)
	for t := range lists {
		nums := make([]int64, 100000)
		for k := range nums {
			nums[k] = 1 + nextRandom()%100000
		}
		lists[t] = nums
	}
	var check int64
	for i := int64(0); i < 1000; i++ {
		best := maxAlternatingSum(lists[(check+i)%20])
		check = (check*31 + best) % 1000000007
	}
	fmt.Printf("1000 calls: checksum %d\n", check)
}
