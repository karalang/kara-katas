// LeetCode #2537 bench, Go: the ★ arm (a sliding window over a count of
// each value, a Go map) over 40 arrays of 100000 values, 10 passes.
package main

import "fmt"

var seed int64 = 2537

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func countGood(nums []int64, k int64) int64 {
	counts := map[int64]int64{}
	var pairs, good int64
	left := 0
	for _, x := range nums {
		c := counts[x]
		pairs += c
		counts[x] = c + 1
		for pairs >= k {
			y := nums[left]
			counts[y]--
			pairs -= counts[y]
			left++
		}
		good += int64(left)
	}
	return good
}

func main() {
	nums := make([][]int64, 40)
	ks := make([]int64, 40)
	for c := range nums {
		nums[c] = make([]int64, 100000)
		for i := range nums[c] {
			nums[c][i] = nextRandom()%2000 + 1
		}
		a := nextRandom()
		b := nextRandom()
		ks[c] = (a*32768+b)%200000 + 1
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % 40
		for i := int64(0); i < 40; i++ {
			c := (start + i) % 40
			check = (check*131 + countGood(nums[c], ks[c]) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 40 arrays of 100000 values: checksum %d\n", check)
}
