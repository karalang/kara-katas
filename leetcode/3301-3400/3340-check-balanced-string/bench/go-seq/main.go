// LeetCode #3340 -- the bench in Go, the ★ arm: one pass over the digits,
// each added when its index is even and taken off when it is odd: the
// string is balanced when the two sums cancel.
package main

import (
	"fmt"
	"strings"
)

func isBalanced(num string) bool {
	var difference int64
	for i := 0; i < len(num); i++ {
		digit := int64(num[i] - '0')
		if i%2 == 0 {
			difference += digit
		} else {
			difference -= digit
		}
	}
	return difference == 0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomDigits(seed *int64, n int, top int64) string {
	digits := "0123456789"
	parts := []string{}
	for i := 0; i < n; i++ {
		at := nextRandom(seed) % top
		parts = append(parts, digits[at:at+1])
	}
	return strings.Join(parts, "")
}

func main() {
	// 800000 strings of 100 digits, the constraints' most, all cut before
	// any is answered from a run of 4000100 random digits, each string
	// starting 5 digits after the last
	seed := int64(3340)
	pool := randomDigits(&seed, 4000100, 10)
	nums := make([]string, 800000)
	for i := range nums {
		nums[i] = strings.Clone(pool[5*i : 5*i+100])
	}
	var balanced, check int64
	for _, num := range nums {
		answer := isBalanced(num)
		if answer {
			balanced++
		}
		var bit int64 = 2
		if answer {
			bit = 1
		}
		check = (check*31 + bit) % 1000000007
	}
	fmt.Printf("%d strings of 100 digits: %d balanced, checksum %d\n", len(nums), balanced, check)
}
