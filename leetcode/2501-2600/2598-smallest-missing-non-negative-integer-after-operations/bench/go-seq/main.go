// LeetCode #2598: Smallest Missing Non-negative Integer After Operations
// -- the ★ arm in Go, benched: the same walk and the same workload as
// mex.kara.
package main

import "fmt"

func findSmallestInteger(nums []int64, value int64) int64 {
	count := make([]int64, value)
	for _, x := range nums {
		count[((x%value)+value)%value]++
	}
	m := int64(0)
	for count[m%value] > 0 {
		count[m%value]--
		m++
	}
	return m
}

var seed int64 = 2598

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	lo := nextRandom()
	return hi*32768 + lo
}

func main() {
	nums := make([]int64, 100000)
	for i := range nums {
		nums[i] = wide()%2000000001 - 1000000000
	}
	var check int64
	for pass := int64(0); pass < 1500; pass++ {
		for j := 0; j < 100; j++ {
			i := wide() % 100000
			nums[i] = wide()%2000000001 - 1000000000
		}
		value := nextRandom()%1000 + 1
		check = (check*31 + findSmallestInteger(nums, value) + pass) % 1000000007
	}
	fmt.Printf("1500 passes over 100000 numbers: checksum %d\n", check)
}
