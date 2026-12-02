// LeetCode #2652: Sum Multiples -- the ★ arm in Go, benched: every number
// from 1 to n, added when 3, 5 or 7 divides it, and the same workload as
// multiples.kara.
package main

import "fmt"

var seed int64 = 2652

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func sumOfMultiples(n int64) int64 {
	var total int64
	for k := int64(1); k <= n; k++ {
		if k%3 == 0 || k%5 == 0 || k%7 == 0 {
			total += k
		}
	}
	return total
}

func main() {
	var check int64
	for q := int64(0); q < 600; q++ {
		hi := nextRandom()
		n := (hi*32768+nextRandom())%1000000 + 1
		check = (check*1009 + sumOfMultiples(n) + q) % 1000000007
	}
	fmt.Printf("600 questions of n up to 1000000: checksum %d\n", check)
}
