// LeetCode #1925: Count Square Sum Triples -- bench: the ★ arm, 3000 calls,
// each `n` from 200 to 250 drawn from the checksum so far
package main

import (
	"fmt"
	"math"
)

// Go has no integer square root: the float root, corrected by a step
func isqrt(x int64) int64 {
	r := int64(math.Sqrt(float64(x)))
	for r*r > x {
		r--
	}
	for (r+1)*(r+1) <= x {
		r++
	}
	return r
}

func countTriples(n int64) int64 {
	count := int64(0)
	for a := int64(1); a <= n; a++ {
		for b := int64(1); b <= n; b++ {
			sum := a*a + b*b
			c := isqrt(sum)
			if c <= n && c*c == sum {
				count++
			}
		}
	}
	return count
}

func main() {
	check := int64(0)
	for i := int64(0); i < 3000; i++ {
		n := 200 + (check+i)%51
		check = (check*31 + countTriples(n)) % 1000000007
	}
	fmt.Printf("3000 calls: checksum %d\n", check)
}
