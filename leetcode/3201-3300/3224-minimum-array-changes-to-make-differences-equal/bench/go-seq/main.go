// LeetCode #3224 -- a difference array over the target gap X. A pair
// (a, b) with a <= b costs nothing when X = b - a; one change reaches
// any X up to max(b, k - a); past that it needs two. Each pair adds its
// cost over the X axis as four steps, and a running sum over 0..=k
// finds the cheapest X. O(n + k)
package main

import "fmt"

func minChanges(nums []int64, k int64) int64 {
	n := int64(len(nums))
	steps := make([]int64, k+2)
	for i := int64(0); i < n/2; i++ {
		low := min(nums[i], nums[n-1-i])
		high := max(nums[i], nums[n-1-i])
		gap := high - low
		reach := max(high, k-low)
		steps[0]++
		steps[gap]--
		steps[gap+1]++
		steps[reach+1]++
	}
	best := n
	var cost int64
	for x := int64(0); x <= k; x++ {
		cost += steps[x]
		best = min(best, cost)
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func draw(top int64, seed *int64) int64 {
	a := nextRandom(seed)
	return (a*32768 + nextRandom(seed)) % (top + 1)
}

func main() {
	seed := int64(3224)
	arrays := make([][]int64, 0, 10)
	for r := 0; r < 10; r++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = draw(100000, &seed)
		}
		for i := 0; i < 25000; i++ {
			nums[99999-2*i] = min(nums[2*i]+nextRandom(&seed)%50, 100000)
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for round := 0; round < 15; round++ {
		for _, nums := range arrays {
			changes := minChanges(nums, 100000)
			total += changes
			check = (check*31 + changes) % 1000000007
		}
	}
	fmt.Printf("10 arrays of 100000 values, 15 rounds: change sum %d, checksum %d\n", total, check)
}
