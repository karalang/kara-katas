// LeetCode #1891 bench -- Go: the star arm (binary search the piece
// length, counting with an early stop at k) on 50 rounds of 20000
// ribbons of length 1 to 100000 from the LCG, k = 30000.
package main

import "fmt"

func pieces(ribbons []int64, length, cap int64) int64 {
	var count int64
	for _, r := range ribbons {
		count += r / length
		if count >= cap {
			return count
		}
	}
	return count
}

func maxLength(ribbons []int64, k int64) int64 {
	var hi int64
	for _, r := range ribbons {
		if r > hi {
			hi = r
		}
	}
	var lo int64
	for lo < hi {
		mid := (lo + hi + 1) / 2
		if pieces(ribbons, mid, k) >= k {
			lo = mid
		} else {
			hi = mid - 1
		}
	}
	return lo
}

func main() {
	var seed int64 = 1891
	var check int64
	for round := 0; round < 50; round++ {
		ribbons := make([]int64, 20000)
		for i := range ribbons {
			seed = (seed*1103515245 + 12345) % 2147483648
			ribbons[i] = 1 + (seed/65536)%100000
		}
		got := maxLength(ribbons, 30000)
		check = (check*131 + got + 1) % 1000000007
	}
	fmt.Printf("50 rounds of 20000 ribbons: checksum %d\n", check)
}
