// LeetCode #3233 -- a number has exactly two proper divisors only when
// it is the square of a prime, 1 and the prime. So the answer is the
// size of the range less the primes p with l <= p * p <= r, found with
// a sieve of Eratosthenes up to the square root of r.
// O(sqrt(r) log log r)
package main

import (
	"fmt"
	"math"
)

func root(x int64) int64 {
	k := int64(math.Sqrt(float64(x)))
	for k*k > x {
		k--
	}
	for (k+1)*(k+1) <= x {
		k++
	}
	return k
}

func nonSpecialCount(l, r int64) int64 {
	top := root(r)
	prime := make([]bool, top+1)
	for i := range prime {
		prime[i] = true
	}
	var special int64
	for p := int64(2); p <= top; p++ {
		if prime[p] {
			if p*p >= l {
				special++
			}
			for m := p * p; m <= top; m += p {
				prime[m] = false
			}
		}
	}
	return r - l + 1 - special
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3233)
	type span struct{ l, r int64 }
	ranges := make([]span, 0, 40)
	for i := 0; i < 40; i++ {
		x := nextRandom(&seed)
		a := 1 + (x*32768+nextRandom(&seed))%1000000000
		x = nextRandom(&seed)
		b := 1 + (x*32768+nextRandom(&seed))%1000000000
		ranges = append(ranges, span{min(a, b), max(a, b)})
	}
	var total, check int64
	for round := 0; round < 70; round++ {
		for _, s := range ranges {
			count := nonSpecialCount(s.l, s.r)
			total += count
			check = (check*31 + count%1000003) % 1000000007
		}
	}
	fmt.Printf("40 ranges, 70 rounds: count sum %d, checksum %d\n", total, check)
}
