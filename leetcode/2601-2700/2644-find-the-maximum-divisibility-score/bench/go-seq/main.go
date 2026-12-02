// LeetCode #2644: Find the Maximum Divisibility Score -- the ★ arm in Go,
// benched: each divisor's score counted over the numbers, a divisor kept
// when its score is larger, or equal and the divisor smaller, and the
// same workload as score.kara.
package main

import "fmt"

var seed int64 = 2644

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func number() int64 {
	hi := nextRandom()
	return (hi*32768+nextRandom())%1000000000 + 1
}

func maxDivScore(nums, divisors []int64) int64 {
	bestD, best := divisors[0], int64(-1)
	for _, d := range divisors {
		var score int64
		for _, x := range nums {
			if x%d == 0 {
				score++
			}
		}
		if score > best || (score == best && d < bestD) {
			bestD, best = d, score
		}
	}
	return bestD
}

func main() {
	const n = 1000
	nums := make([]int64, n)
	divisors := make([]int64, n)
	for i := range nums {
		nums[i] = number()
	}
	for i := range divisors {
		divisors[i] = nextRandom()%200 + 2
	}
	var check int64
	for pass := int64(0); pass < 200; pass++ {
		for k := 0; k < 10; k++ {
			i := nextRandom() % n
			nums[i] = number()
			j := nextRandom() % n
			divisors[j] = nextRandom()%200 + 2
		}
		check = (check*1009 + maxDivScore(nums, divisors) + pass) % 1000000007
	}
	fmt.Printf("200 passes over 1000 numbers and 1000 divisors: checksum %d\n", check)
}
