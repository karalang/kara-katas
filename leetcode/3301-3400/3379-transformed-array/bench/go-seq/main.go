// LeetCode #3379 -- the bench in Go, the ★ arm: each place reads the value
// as many places away as its own value says, the array wrapping around;
// that place is i plus the value taken modulo n into 0..n, Go's `%` made
// non-negative.
package main

import "fmt"

func constructTransformedArray(nums []int64) []int64 {
	n := int64(len(nums))
	result := make([]int64, 0, n)
	for i := int64(0); i < n; i++ {
		j := (i + nums[i]) % n
		if j < 0 {
			j += n
		}
		result = append(result, nums[j])
	}
	return result
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 100 values from -100 to 100, the constraints' most, drawn once; then
	// 800000 rounds, the r-th drawing one value anew and transforming the
	// array again, its values summed
	seed := int64(3379)
	nums := make([]int64, 100)
	for i := range nums {
		nums[i] = nextRandom(&seed)%201 - 100
	}
	var total, check int64
	for r := 0; r < 800000; r++ {
		nums[r%100] = nextRandom(&seed)%201 - 100
		result := constructTransformedArray(nums)
		var got int64
		for _, v := range result {
			got += v
		}
		total += got
		check = (check*31 + got + 10001) % 1000000007
	}
	fmt.Printf("800000 rounds over 100 values: sum %d, checksum %d\n", total, check)
}
