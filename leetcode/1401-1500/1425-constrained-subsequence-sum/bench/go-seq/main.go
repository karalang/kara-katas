package main

import (
	"fmt"
	"math"
)

// The deque is a ring of n places, as many as the window can hold.
func constrainedSubsetSum(nums []int32, k int32) int32 {
	n := int64(len(nums))
	kk := int64(k)
	best := make([]int32, n)
	ring := make([]int64, n)
	var head, size int64
	answer := int32(math.MinInt32)
	for i := int64(0); i < n; i++ {
		if size > 0 && ring[head] == i-kk-1 {
			head = (head + 1) % n
			size--
		}
		var before int32
		if size > 0 && best[ring[head]] > 0 {
			before = best[ring[head]]
		}
		best[i] = nums[i] + before
		if best[i] > answer {
			answer = best[i]
		}
		for size > 0 && best[ring[(head+size-1)%n]] <= best[i] {
			size--
		}
		ring[(head+size)%n] = i
		size++
	}
	return answer
}

func main() {
	var seed int64 = 1425
	pool := make([]int32, 1000000)
	for i := range pool {
		seed = (seed*1103515245 + 12345) % 2147483648
		pool[i] = int32(seed/65536%20001 - 10000)
	}
	var check int64
	for w := 0; w < 500; w++ {
		seed = (seed*1103515245 + 12345) % 2147483648
		start := seed / 65536 % 900001
		seed = (seed*1103515245 + 12345) % 2147483648
		k := int32(1 + seed/65536%1000)
		check = (check*131 + int64(constrainedSubsetSum(pool[start:start+100000], k))) % 1000000007
	}
	fmt.Printf("500 windows of 10^5 numbers: checksum %d\n", check)
}
