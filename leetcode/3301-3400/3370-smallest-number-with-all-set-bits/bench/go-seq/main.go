// LeetCode #3370 -- the bench in Go, the ★ arm: the numbers whose binary
// is all 1s, each twice the last and one more, walked up to the first no
// less than n.
package main

import "fmt"

func smallestNumber(n int64) int64 {
	x := int64(1)
	for x < n {
		x = 2*x + 1
	}
	return x
}

func main() {
	// 9 * 10^6 values of n from 1 to 1000, the constraints' range, the
	// i-th 1 + (7919 i + the running sum % 10) % 1000, so no answer can
	// be worked out ahead of the one before
	var total, check int64
	for i := int64(0); i < 9000000; i++ {
		got := smallestNumber(1 + (7919*i+total%10)%1000)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("9000000 n: sum %d, checksum %d\n", total, check)
}
