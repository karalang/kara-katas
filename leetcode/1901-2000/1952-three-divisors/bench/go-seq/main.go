// LeetCode #1952 bench: 3000000 calls of the ★ arm, each on the `n` from 1
// to 10^4 the checksum so far picks, half of them squares.
package main

import "fmt"

// exactly three divisors, 1, p and p^2, is the square of a prime
func isThree(n int64) bool {
	r := int64(1)
	for (r+1)*(r+1) <= n {
		r++
	}
	if r*r != n || r < 2 {
		return false
	}
	for d := int64(2); d*d <= r; d++ {
		if r%d == 0 {
			return false
		}
	}
	return true
}

func main() {
	var check int64
	for c := 0; c < 3000000; c++ {
		r := 1 + check%100
		n := 1 + check%10000
		if check%2 == 0 {
			n = r * r
		}
		v := int64(3)
		if isThree(n) {
			v = 7
		}
		check = (check*31 + v) % 1000000007
	}
	fmt.Printf("3000000 calls: checksum %d\n", check)
}
