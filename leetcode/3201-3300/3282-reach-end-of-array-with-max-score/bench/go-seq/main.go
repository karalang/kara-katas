// LeetCode #3282 -- the bench, in Go, the same as reach.kara: the score
// is the sum, over the first n - 1 places, of the largest value so far.
package main

import "fmt"

func findMaximumScore(nums []int64) int64 {
	var best, score int64
	for _, x := range nums[:len(nums)-1] {
		if x > best {
			best = x
		}
		score += best
	}
	return score
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 60 arrays of 100000 values from 1 to 10^5, the constraints' most,
	// all drawn before any is answered; each answered 5 times, from
	// index 0, 1, 2, 3 and 4 on
	seed := int64(3282)
	arrays := [][]int64{}
	for a := 0; a < 60; a++ {
		nums := make([]int64, 100000)
		for i := range nums {
			hi := nextRandom(&seed)
			nums[i] = 1 + (hi*32768+nextRandom(&seed))%100000
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for _, nums := range arrays {
		for skip := 0; skip < 5; skip++ {
			copied := append([]int64(nil), nums[skip:]...)
			score := findMaximumScore(copied)
			total += score
			check = (check*31 + score) % 1000000007
		}
	}
	fmt.Printf("60 arrays of 100000 values, 5 starts: score sum %d, checksum %d\n", total, check)
}
