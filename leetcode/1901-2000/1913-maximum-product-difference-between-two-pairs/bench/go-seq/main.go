// LeetCode #1913: Maximum Product Difference Between Two Pairs --
// the bench in Go: the ★ arm over 10000 calls, as max_product_difference.kara.
package main

import (
	"fmt"
	"math"
)

func maxProductDifference(nums []int64) int64 {
	var big1, big2 int64
	small1, small2 := int64(math.MaxInt64), int64(math.MaxInt64)
	for _, x := range nums {
		if x > big1 {
			big2 = big1
			big1 = x
		} else if x > big2 {
			big2 = x
		}
		if x < small1 {
			small2 = small1
			small1 = x
		} else if x < small2 {
			small2 = x
		}
	}
	return big1*big2 - small1*small2
}

var seed int64 = 1913

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 20)
	for t := range lists {
		nums := make([]int64, 10000)
		for k := range nums {
			nums[k] = 1 + nextRandom()%10000
		}
		lists[t] = nums
	}
	var check int64
	for i := int64(0); i < 10000; i++ {
		best := maxProductDifference(lists[(check+i)%20])
		check = (check*31 + best) % 1000000007
	}
	fmt.Printf("10000 calls: checksum %d\n", check)
}
