// LeetCode #3133 -- the ★ arm in Go: x with n - 1 written into its zero
// bits, lowest first.
package main

import "fmt"

func minEnd(n, x int64) int64 {
	result, rest, bit := x, n-1, 0
	for rest > 0 {
		if (x>>bit)&1 == 0 {
			result |= (rest & 1) << bit
			rest >>= 1
		}
		bit++
	}
	return result
}

func main() {
	count := int64(1200000)
	check := int64(0)
	for i := int64(0); i < count; i++ {
		n := 1 + i*2654435761%100000000
		x := 1 + (i*40503+12345)%100000000
		check = (check*31 + minEnd(n, x)%1000000007) % 1000000007
	}
	fmt.Printf("%d pairs up to 10^8: checksum %d\n", count, check)
}
