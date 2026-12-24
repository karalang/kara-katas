// LeetCode #3426 bench -- Go: the star arm (closed form
// with factorial and inverse-factorial tables rebuilt
// up to mn on every call) on 200 queries from the LCG,
// each with m in 100..1000, n = 100000 / m so mn is just
// under the 100000 constraint, and k in 2..mn. The
// checksum folds in each answer. Generation is inside
// the timed region.
package main

import "fmt"

const mod int64 = 1000000007

func powMod(base, exp int64) int64 {
	result := int64(1)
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

func distanceSum(m, n, k int64) int64 {
	if k < 2 || k > m*n {
		return 0
	}
	cells := m * n
	fact := make([]int64, cells+1)
	fact[0] = 1
	for i := int64(1); i <= cells; i++ {
		fact[i] = fact[i-1] * i % mod
	}
	invFact := make([]int64, cells+1)
	invFact[cells] = powMod(fact[cells], mod-2)
	for i := cells; i >= 1; i-- {
		invFact[i-1] = invFact[i] * i % mod
	}
	comb := fact[cells-2] * invFact[k-2] % mod * invFact[cells-k] % mod
	rowTri := (m + 1) * m * (m - 1) / 6
	colTri := (n + 1) * n * (n - 1) / 6
	pair := (n%mod)*(n%mod)%mod*(rowTri%mod)%mod +
		(m%mod)*(m%mod)%mod*(colTri%mod)%mod
	return comb * (pair % mod) % mod
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3426
	var check int64
	for q := 0; q < 200; q++ {
		m := 100 + nextRandom(&seed)%901
		n := 100000 / m
		k := 2 + nextRandom(&seed)%(m*n-1)
		got := distanceSum(m, n, k)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 queries: checksum %d\n", check)
}
