// LeetCode #2464 bench -- Go: the star arm (DP from the
// right with a prime-factor last-occurrence table) on 400
// random cases from the LCG: 1..1000 elements each, values
// 1..32768 (the LCG output range, shifted by one).
package main

import "fmt"

func primeFactors(x int64) []int64 {
	var factors []int64
	rest := x
	var d int64 = 2
	for d*d <= rest {
		if rest%d == 0 {
			factors = append(factors, d)
			for rest%d == 0 {
				rest /= d
			}
		}
		if d == 2 {
			d = 3
		} else {
			d += 2
		}
	}
	if rest > 1 {
		factors = append(factors, rest)
	}
	return factors
}

func validSubarraySplit(nums []int64) int64 {
	n := int64(len(nums))
	if n == 0 {
		return 0
	}
	var maxV int64
	for _, x := range nums {
		if x > maxV {
			maxV = x
		}
	}
	inf := n + 1
	bestForPrime := make([]int64, maxV+1)
	for p := range bestForPrime {
		bestForPrime[p] = inf
	}
	f := make([]int64, n+1)
	for i := range f {
		f[i] = inf
	}
	f[n] = 0
	for i := n - 1; i >= 0; i-- {
		factors := primeFactors(nums[i])
		restBest := inf
		if nums[i] > 1 {
			restBest = f[i+1]
		}
		for _, p := range factors {
			if bestForPrime[p] < restBest {
				restBest = bestForPrime[p]
			}
		}
		if restBest <= n {
			f[i] = restBest + 1
		}
		for _, p := range factors {
			if f[i+1] < bestForPrime[p] {
				bestForPrime[p] = f[i+1]
			}
		}
	}
	if f[0] > n {
		return -1
	}
	return f[0]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2464
	var check int64
	for c := 0; c < 400; c++ {
		n := 1 + nextRandom(&seed)%1000
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+nextRandom(&seed))
		}
		got := validSubarraySplit(nums)
		check = (check*131 + got + 2) % 1000000007
	}
	fmt.Printf("400 random cases: checksum %d\n", check)
}
