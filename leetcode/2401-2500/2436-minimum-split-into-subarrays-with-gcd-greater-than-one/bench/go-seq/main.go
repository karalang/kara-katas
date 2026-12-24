// LeetCode #2436 bench -- Go: the star arm (greedy, cut as
// late as possible) on 2000 random cases from the LCG:
// 1..1000 elements each, values 2..32769 (the LCG output
// range, capped at 10^9).
package main

import "fmt"

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func minimumSplits(nums []int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	var parts int64 = 1
	g := nums[0]
	if g == 1 {
		return -1
	}
	for _, x := range nums[1:] {
		h := gcd(g, x)
		if h == 1 {
			if x == 1 {
				return -1
			}
			parts++
			g = x
		} else {
			g = h
		}
	}
	return parts
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2436
	var check int64
	for c := 0; c < 2000; c++ {
		n := 1 + nextRandom(&seed)%1000
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums, 2+nextRandom(&seed)%999999999)
		}
		got := minimumSplits(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
