// LeetCode #2550 bench, Go: the ★ arm (2^n - 2 by square-and-multiply
// modulo 10^9 + 7) over 100000 values of n, 10 passes.
package main

import "fmt"

var seed int64 = 2550

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

const mod = 1000000007

func monkeyMove(n int64) int64 {
	power, base, e := int64(1), int64(2), n
	for e > 0 {
		if e%2 == 1 {
			power = power * base % mod
		}
		base = base * base % mod
		e /= 2
	}
	return (power - 2 + mod) % mod
}

func main() {
	const n = 100000
	values := make([]int64, n)
	for i := range values {
		values[i] = wideRandom()%999999998 + 3
	}
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % n
		for i := int64(0); i < n; i++ {
			a := monkeyMove(values[(start+i)%n])
			check = (check*31 + a + 100 + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 100000 values of n: checksum %d\n", check)
}
