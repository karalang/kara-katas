// LeetCode #2653: Sliding Subarray Beauty -- the ★ arm in Go, benched: a
// count of each value from -50 to -1 kept as the window slides, the
// counts walked up from -50 until x negatives have been passed, and the
// same workload as beauty.kara.
package main

import "fmt"

var seed int64 = 2653

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func getSubarrayBeauty(nums []int64, k int, x int64) []int64 {
	count := make([]int64, 50)
	out := []int64{}
	for i := 0; i < len(nums); i++ {
		if nums[i] < 0 {
			count[nums[i]+50]++
		}
		if i >= k && nums[i-k] < 0 {
			count[nums[i-k]+50]--
		}
		if i >= k-1 {
			var seen, beauty int64
			for j := 0; j < 50; j++ {
				seen += count[j]
				if seen >= x {
					beauty = int64(j) - 50
					break
				}
			}
			out = append(out, beauty)
		}
	}
	return out
}

func main() {
	const n = 100000
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = nextRandom()%101 - 50
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for k := 0; k < 100; k++ {
			hi := nextRandom()
			i := (hi*32768 + nextRandom()) % n
			nums[i] = nextRandom()%101 - 50
		}
		x := nextRandom()%500 + 1
		var total int64
		for _, b := range getSubarrayBeauty(nums, 1000, x) {
			total += b
		}
		check = (check*1009 - total + pass) % 1000000007
	}
	fmt.Printf("200 passes over 100000 numbers: checksum %d\n", check)
}
