// Bench for LeetCode #3610: the star
// arm on 500 queries generated in the
// loop from the LCG seeded 3610 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// Each query draws n uniform in
// 1..1000 and then m uniform in
// 1..1000, so the sieve and the
// unbounded- knapsack DP run at
// ceiling scale with the usable-prime
// count min(m, pi(n)) varying per
// query. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans + 1) % 1000000007 and
// prints "500 cases: checksum N".
//

package main

import "fmt"

func minPrimes(n, m int64) int64 {
	isPrime := make([]bool, n+1)
	for i := range isPrime {
		isPrime[i] = true
	}
	isPrime[0] = false
	isPrime[1] = false
	for p := int64(2); p*p <= n; p++ {
		if isPrime[p] {
			for j := p * p; j <= n; j += p {
				isPrime[j] = false
			}
		}
	}
	inf := int64(1000000)
	dp := make([]int64, n+1)
	for i := range dp {
		dp[i] = inf
	}
	dp[0] = 0
	var taken int64
	for q := int64(2); q <= n && taken < m; q++ {
		if isPrime[q] {
			taken++
			for s := q; s <= n; s++ {
				if dp[s-q]+1 < dp[s] {
					dp[s] = dp[s-q] + 1
				}
			}
		}
	}
	if dp[n] >= inf {
		return -1
	}
	return dp[n]
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3610
	var check int64
	for i := 0; i < 500; i++ {
		n := 1 + nextRandom(&state)%1000
		m := 1 + nextRandom(&state)%1000
		ans := minPrimes(n, m)
		check = (check*131 + ans + 1) %
			1000000007
	}
	fmt.Printf("500 cases: checksum %d\n",
		check)
}
