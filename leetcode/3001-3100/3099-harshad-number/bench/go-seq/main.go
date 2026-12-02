// LeetCode #3099 bench -- the ★ arm's mirror: the digits peeled off with
// % 10 and / 10 and summed, then x tested against the sum.
package main

import "fmt"

func sumOfTheDigitsOfHarshadNumber(x int64) int64 {
	digits := int64(0)
	rest := x
	for rest > 0 {
		digits += rest % 10
		rest /= 10
	}
	if x%digits == 0 {
		return digits
	}
	return -1
}

func main() {
	limit := int64(8000000)
	total, check := int64(0), int64(0)
	for x := int64(1); x <= limit; x++ {
		answer := sumOfTheDigitsOfHarshadNumber(x)
		total += answer
		check = (check*31 + answer + 1) % 1000000007
	}
	fmt.Printf("1 to %d: answer sum %d, checksum %d\n", limit, total, check)
}
