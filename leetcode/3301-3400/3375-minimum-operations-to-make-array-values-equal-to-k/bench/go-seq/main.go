// LeetCode #3375 -- the bench in Go, the ★ arm: a value below k means it
// cannot be done; otherwise every distinct value above k takes one
// operation, so the answer is how many there are, counted in a map used
// as a set.
package main

import "fmt"

func minOperations(nums []int64, k int64) int64 {
	for _, x := range nums {
		if x < k {
			return -1
		}
	}
	above := map[int64]struct{}{}
	for _, x := range nums {
		if x > k {
			above[x] = struct{}{}
		}
	}
	return int64(len(above))
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 100 values from 51 to 100, the constraints' most, drawn once; then
	// 1000000 rounds, the r-th setting one value anew from 51 to 100 and
	// answering with k = 1 + r % 50, or 50 more than that half the time,
	// when most rounds answer -1
	seed := int64(3375)
	nums := make([]int64, 100)
	for i := range nums {
		nums[i] = 51 + nextRandom(&seed)%50
	}
	var total, check int64
	for r := int64(0); r < 1000000; r++ {
		nums[r%100] = 51 + nextRandom(&seed)%50
		k := 1 + r%50 + (nextRandom(&seed)%2)*50
		got := minOperations(nums, k)
		total += got
		check = (check*31 + got + 1) % 1000000007
	}
	fmt.Printf("1000000 rounds over 100 values: sum %d, checksum %d\n", total, check)
}
