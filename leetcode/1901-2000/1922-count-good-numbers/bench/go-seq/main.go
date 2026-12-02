// LeetCode #1922: Count Good Numbers -- bench: the ★ arm, 1000000 calls,
// each number of places up to 10^15 drawn from the checksum so far
package main

import "fmt"

const MOD int64 = 1000000007

func power(base, exp int64) int64 {
	result := int64(1)
	b := base % MOD
	e := exp
	for e > 0 {
		if e%2 == 1 {
			result = result * b % MOD
		}
		b = b * b % MOD
		e /= 2
	}
	return result
}

func countGoodNumbers(n int64) int64 {
	return power(5, (n+1)/2) * power(4, n/2) % MOD
}

func main() {
	check := int64(0)
	for i := int64(0); i < 1000000; i++ {
		n := 1 + (check*1000003+i*7919)%1000000000000000
		check = (check*31 + countGoodNumbers(n)) % MOD
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
