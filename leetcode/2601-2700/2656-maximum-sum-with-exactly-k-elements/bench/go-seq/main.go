// LeetCode #2656: Maximum Sum With Exactly K Elements -- the ★ arm in Go,
// benched: the largest number found by one scan, the score in closed
// form, and the same workload as score.kara.
package main

import "fmt"

var seed int64 = 2656

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func big() int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768+b)%1000000000 + 1
}

func maximizeSum(nums []int64, k int64) int64 {
	m := nums[0]
	for _, v := range nums {
		if v > m {
			m = v
		}
	}
	return k*m + k*(k-1)/2
}

func main() {
	const n = 200000
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = big()
	}
	var check int64
	for pass := int64(0); pass < 2000; pass++ {
		for j := 0; j < 100; j++ {
			a := nextRandom()
			b := nextRandom()
			nums[(a*32768+b)%n] = big()
		}
		k := nextRandom()%1000 + 1
		answer := maximizeSum(nums, k)
		check = (check*1009 + answer + pass) % 1000000007
	}
	fmt.Printf("2000 passes over 200000 numbers: checksum %d\n", check)
}
