// LeetCode #1438 bench -- Go: the ★ arm (two monotonic deques of
// indices, each a slice walked by head and tail) on 200 windows of
// 100000 numbers at limit 500, each window's place in a pool of 200000
// drawn numbers from 1 to 1000 taken from the checksum so far.
package main

import "fmt"

func longestSubarray(nums []int32, limit int32) int64 {
	inc := make([]int, 0, len(nums))
	dec := make([]int, 0, len(nums))
	incHead, decHead := 0, 0
	left, best := 0, 0
	for right := range nums {
		for len(inc) > incHead && nums[inc[len(inc)-1]] >= nums[right] {
			inc = inc[:len(inc)-1]
		}
		inc = append(inc, right)
		for len(dec) > decHead && nums[dec[len(dec)-1]] <= nums[right] {
			dec = dec[:len(dec)-1]
		}
		dec = append(dec, right)
		for nums[dec[decHead]]-nums[inc[incHead]] > limit {
			if dec[decHead] == left {
				decHead++
			}
			if inc[incHead] == left {
				incHead++
			}
			left++
		}
		if right-left+1 > best {
			best = right - left + 1
		}
	}
	return int64(best)
}

func main() {
	seed := int64(1438)
	pool := make([]int32, 200000)
	for i := range pool {
		seed = (seed*1103515245 + 12345) % 2147483648
		pool[i] = int32(seed%1000 + 1)
	}
	check := int64(0)
	for r := int64(0); r < 200; r++ {
		at := (check + r*7919) % 100001
		check = (check*131 + longestSubarray(pool[at:at+100000], 500)) % 1000000007
	}
	fmt.Printf("200 windows of 100000 numbers: checksum %d\n", check)
}
