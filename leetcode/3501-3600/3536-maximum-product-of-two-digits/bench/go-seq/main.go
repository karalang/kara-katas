// LeetCode #3536 bench -- Go: the star arm
// (one pass keeping the two largest digits)
// on 8000000 values generated in the loop
// from the LCG (seed 3536): each step
// advances seed = (seed * 1103515245 +
// 12345) % 2147483648 and takes n = 10 +
// seed % 999999991, covering the full
// constraint range 10..=10^9. Generation is
// inside the timed region. The checksum
// folds in every answer as check = (check *
// 131 + got) % 1000000007.
package main

import "fmt"

func maxProduct(n int64) int64 {
	x := n
	var top int64
	var second int64
	for x > 0 {
		d := x % 10
		if d > top {
			second = top
			top = d
		} else if d > second {
			second = d
		}
		x /= 10
	}
	return top * second
}

func main() {
	var seed int64 = 3536
	var check int64
	for i := 0; i < 8000000; i++ {
		seed = (seed*1103515245 + 12345) % 2147483648
		n := 10 + seed%999999991
		check = (check*131 + maxProduct(n)) % 1000000007
	}
	fmt.Printf("8000000 values: checksum %d\n", check)
}
