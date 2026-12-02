// LeetCode #1969 bench: 10^6 calls of the ★ arm, each on the `p` from 1 to
// 60 the checksum so far picks.

package main

import "fmt"

const MOD int64 = 1000000007

// `base` to the power `e`, modulo `MOD`, by squaring
func power(base, e int64) int64 {
	result := int64(1)
	b := base % MOD
	for e > 0 {
		if e%2 == 1 {
			result = result * b % MOD
		}
		b = b * b % MOD
		e /= 2
	}
	return result
}

func minNonZeroProduct(p int64) int64 {
	// the largest value times `2^p - 2` to the power of the number of
	// pairs, `2^(p - 1) - 1`
	top := (int64(1) << p) - 1
	return top % MOD * power(top-1, (int64(1)<<(p-1))-1) % MOD
}

func main() {
	var check int64
	for r := 0; r < 1000000; r++ {
		check = (check*31 + minNonZeroProduct(check%60+1)) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
