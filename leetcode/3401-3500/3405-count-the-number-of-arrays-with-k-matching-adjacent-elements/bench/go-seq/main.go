// LeetCode #3405 bench -- Go: the star arm (factorial and
// inverse-factorial tables precomputed up to n on every
// call, then C(n - 1, k) * m * (m - 1) ^ (n - k - 1) mod
// 1e9 + 7) on 200 queries from the LCG, each at
// n = 100000 with m in 1..100000 and k in 0..99999, so
// every call rebuilds both 100001-entry tables. The
// checksum folds in each answer.
package main

import "fmt"

const mod int64 = 1000000007

func powMod(base int64, exp int64) int64 {
	var result int64 = 1
	b := base % mod
	e := exp
	for e > 0 {
		if e%2 == 1 {
			result = result * b % mod
		}
		b = b * b % mod
		e /= 2
	}
	return result
}

func countGoodArrays(n int64, m int64, k int64) int64 {
	fact := make([]int64, n+1)
	fact[0] = 1
	for i := int64(1); i <= n; i++ {
		fact[i] = fact[i-1] * i % mod
	}
	invFact := make([]int64, n+1)
	invFact[n] = powMod(fact[n], mod-2)
	for i := n; i >= 1; i-- {
		invFact[i-1] = invFact[i] * i % mod
	}
	comb := fact[n-1] * invFact[k] % mod * invFact[n-1-k] % mod
	return comb * (m % mod) % mod * powMod(m-1, n-k-1) % mod
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3405
	var check int64
	for q := 0; q < 200; q++ {
		m := 1 + nextRandom(&seed)%100000
		k := nextRandom(&seed) % 100000
		check = (check*131 + countGoodArrays(100000, m, k)) % 1000000007
	}
	fmt.Printf("200 queries: checksum %d\n", check)
}
