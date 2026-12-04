// LeetCode #3334 -- the bench in Go, the ★ arm: the gcd and the lcm of
// every prefix and of every suffix, so that taking out the number at `i`
// leaves the gcd of the prefix before it with the suffix after it, and
// the same for the lcm.
package main

import "fmt"

func gcd(a, b int64) int64 {
	if b == 0 {
		return a
	}
	return gcd(b, a%b)
}

func lcm(a, b int64) int64 {
	return a / gcd(a, b) * b
}

func maxScore(nums []int64) int64 {
	n := len(nums)
	prefixGcd := make([]int64, n+1)
	prefixLcm := make([]int64, n+1)
	prefixLcm[0] = 1
	for i := 0; i < n; i++ {
		prefixGcd[i+1] = gcd(prefixGcd[i], nums[i])
		prefixLcm[i+1] = lcm(prefixLcm[i], nums[i])
	}
	suffixGcd := make([]int64, n+1)
	suffixLcm := make([]int64, n+1)
	suffixLcm[n] = 1
	for i := n - 1; i >= 0; i-- {
		suffixGcd[i] = gcd(suffixGcd[i+1], nums[i])
		suffixLcm[i] = lcm(suffixLcm[i+1], nums[i])
	}
	best := prefixGcd[n] * prefixLcm[n]
	for i := 0; i < n; i++ {
		g := gcd(prefixGcd[i], suffixGcd[i+1])
		l := lcm(prefixLcm[i], suffixLcm[i+1])
		best = max(best, g*l)
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 60000 arrays of 100 numbers, the constraints' most, all drawn
	// before any is answered: each a base of 1 to 6 times 1 to a top that
	// keeps it at most 30
	seed := int64(3334)
	arrays := [][]int64{}
	for a := 0; a < 60000; a++ {
		base := 1 + nextRandom(&seed)%6
		top := 1 + nextRandom(&seed)%(30/base)
		nums := make([]int64, 100)
		for i := range nums {
			nums[i] = base * (1 + nextRandom(&seed)%top)
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for _, nums := range arrays {
		score := maxScore(nums)
		total += score
		check = (check*31 + score) % 1000000007
	}
	fmt.Printf("%d arrays of 100 numbers: sum %d, checksum %d\n", len(arrays), total, check)
}
