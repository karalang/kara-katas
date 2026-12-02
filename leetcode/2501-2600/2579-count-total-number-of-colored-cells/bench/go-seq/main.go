// LeetCode #2579: Count Total Number of Colored Cells -- the ★ arm's
// closed form, benched; mirrors cells.kara.
package main

import "fmt"

func coloredCells(n int64) int64 {
	return 2*n*(n-1) + 1
}

var seed int64 = 2579

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var check int64
	for k := 0; k < 20000000; k++ {
		hi := nextRandom()
		n := hi*32768%100000 + nextRandom()%2 + 1
		check = (check*31 + coloredCells(n)) % 1000000007
	}
	fmt.Printf("20000000 values of n to 10^5: checksum %d\n", check)
}
