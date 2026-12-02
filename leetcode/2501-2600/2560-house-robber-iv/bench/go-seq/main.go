// LeetCode #2560 bench, Go: the ★ arm (a binary search on the
// capability, each test a greedy count) over 20 streets of 20000 houses,
// 3 passes.
package main

import "fmt"

var seed int64 = 2560

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func robs(nums []int64, limit int64) int64 {
	var count int64
	i := 0
	for i < len(nums) {
		if nums[i] <= limit {
			count++
			i += 2
		} else {
			i++
		}
	}
	return count
}

func minCapability(nums []int64, k int64) int64 {
	lo, hi := nums[0], nums[0]
	for _, x := range nums {
		lo = min(lo, x)
		hi = max(hi, x)
	}
	for lo < hi {
		mid := lo + (hi-lo)/2
		if robs(nums, mid) >= k {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	return lo
}

func main() {
	streets := make([][]int64, 20)
	for s := range streets {
		streets[s] = make([]int64, 20000)
		for i := range streets[s] {
			streets[s][i] = wideRandom()%1000000000 + 1
		}
	}
	n := int64(len(streets))
	var check int64
	for pass := int64(0); pass < 3; pass++ {
		start := check % n
		k := 2000 + pass*3000
		for i := int64(0); i < n; i++ {
			a := minCapability(streets[(start+i)%n], k)
			check = (check*31 + a + pass) % 1000000007
		}
	}
	fmt.Printf("3 passes over 20 streets of 20000 houses: checksum %d\n", check)
}
