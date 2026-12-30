// Bench for LeetCode #3658: the star
// arm on 5000000 random n in 1..=1000
// from the LCG seeded 3658 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536, n
// = 1 + draw % 1000 -- continuing
// across cases, so n varies over the
// whole constraint range and no
// implementation can specialize the
// gcd to a constant. Each case forms
// the closed forms n * n and n * (n +
// 1) and takes their gcd; the work is
// the generation step, the two
// products, the gcd, and the sink
// fold, the same for every
// implementation. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans) % 1000000007 and prints
// "5000000 cases: checksum N". Go's
// math/big aside, there is no int64
// gcd in the standard library, so the
// mirror runs Euclid's algorithm by
// hand, the same algorithm i64.gcd
// performs.

package main

import "fmt"

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func gcdOfOddEvenSums(n int64) int64 {
	if n < 1 {
		return -1
	}
	return gcd(n*n, n*(n+1))
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3658)
	var check int64
	for c := 0; c < 5000000; c++ {
		n := 1 + nextRandom(&state)%1000
		ans := gcdOfOddEvenSums(n)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("5000000 cases: checksum %d\n", check)
}
