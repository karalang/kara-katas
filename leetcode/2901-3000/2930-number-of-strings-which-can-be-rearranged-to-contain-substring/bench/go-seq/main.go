// LeetCode #2930: Number of Strings Which Can Be Rearranged to Contain
// Substring -- the bench's Go mirror (see ../count.kara).
package main

import "fmt"

const MOD = 1000000007

func power(base, exp int64) int64 {
	result, b, e := int64(1), base%MOD, exp
	for e > 0 {
		if e&1 == 1 {
			result = result * b % MOD
		}
		b = b * b % MOD
		e >>= 1
	}
	return result
}

// strings of `e` and `others` other letters with at most one `e`
func fewE(others, n int64) int64 {
	return (power(others, n) + n%MOD*power(others, n-1)) % MOD
}

func stringCount(n int64) int64 {
	short := 2*power(25, n) + fewE(25, n) - power(24, n) - 2*fewE(24, n) + fewE(23, n)
	return ((power(26, n)-short)%MOD + 2*MOD) % MOD
}

func main() {
	const rounds = 6
	var check int64
	for round := int64(0); round < rounds; round++ {
		for n := int64(1); n <= 100000; n++ {
			check = (check*31 + stringCount(n) + round) % 1000000007
		}
	}
	fmt.Printf("100000 lengths, %d rounds: checksum %d\n", rounds, check)
}
