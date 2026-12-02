// LeetCode #2601: Prime Subtraction Operation -- the ★ arm in Go, benched:
// the same sieve and greedy and the same workload as prime.kara.
package main

import "fmt"

func primeSubOperation(nums []int64) bool {
	prime := make([]bool, 1001)
	for i := range prime {
		prime[i] = true
	}
	prime[0], prime[1] = false, false
	for i := 2; i <= 1000; i++ {
		if prime[i] {
			for j := i * i; j <= 1000; j += i {
				prime[j] = false
			}
		}
	}
	largestBelow := make([]int64, 1002)
	for m := 1; m <= 1001; m++ {
		if prime[m-1] {
			largestBelow[m] = int64(m - 1)
		} else {
			largestBelow[m] = largestBelow[m-1]
		}
	}
	prev := int64(0)
	for _, x := range nums {
		if x <= prev {
			return false
		}
		prev = x - largestBelow[x-prev]
	}
	return true
}

var seed int64 = 2601

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func clamp(v int64) int64 {
	return min(max(v, 1), 1000)
}

func main() {
	nums := make([]int64, 0, 150)
	x := int64(0)
	for i := 0; i < 150; i++ {
		x = clamp(x + nextRandom()%14 - 3)
		nums = append(nums, x)
	}
	var check int64
	for pass := int64(0); pass < 200000; pass++ {
		i := nextRandom() % 150
		nums[i] = clamp(nums[i] + nextRandom()%7 - 3)
		answer := int64(0)
		if primeSubOperation(nums) {
			answer = 1
		}
		check = (check*31 + answer + pass) % 1000000007
	}
	fmt.Printf("200000 passes over 150 numbers: checksum %d\n", check)
}
