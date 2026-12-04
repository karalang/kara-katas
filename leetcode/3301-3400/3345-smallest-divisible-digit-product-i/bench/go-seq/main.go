// LeetCode #3345 -- the bench in Go, the ★ arm: counting up from `n`,
// each number's digits peeled off with `% 10` and `/ 10` and multiplied,
// and the first whose product `t` divides is the answer.
package main

import "fmt"

func digitProduct(x int64) int64 {
	product := int64(1)
	rest := x
	for rest > 0 {
		product *= rest % 10
		rest /= 10
	}
	return product
}

func smallestNumber(n, t int64) int64 {
	x := n
	for digitProduct(x)%t != 0 {
		x++
	}
	return x
}

func main() {
	// every n from 1 to 1000000 with every t from 1 to 10
	var total, check int64
	for n := int64(1); n <= 1000000; n++ {
		for t := int64(1); t <= 10; t++ {
			x := smallestNumber(n, t)
			total += x
			check = (check*31 + x) % 1000000007
		}
	}
	fmt.Printf("every n to 1000000, every t to 10: sum %d, checksum %d\n", total, check)
}
