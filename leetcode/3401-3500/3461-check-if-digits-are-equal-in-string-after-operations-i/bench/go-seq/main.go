// LeetCode #3461 bench -- Go: the star arm (binomial
// coefficients modulo 10 via Lucas's theorem mod 2 and
// mod 5, lifted by CRT) on 2000 random digit strings from
// the LCG, each 800..1600 digits -- far past the stated
// 100-digit constraint, which is where skipping the
// quadratic simulation pays. The checksum folds in each
// answer.
package main

import "fmt"

func smallBinom(n, k int64) int64 {
	if k < 0 || k > n {
		return 0
	}
	kk := k
	if k > n-k {
		kk = n - k
	}
	r := int64(1)
	for t := int64(1); t <= kk; t++ {
		r = r * (n - kk + t) / t
	}
	return r
}

func binomMod10(m, i int64) int64 {
	var mod2 int64
	if (i & m) == i {
		mod2 = 1
	}
	mod5 := int64(1)
	mm, ii := m, i
	for mm > 0 || ii > 0 {
		md, id := mm%5, ii%5
		if id > md {
			mod5 = 0
			break
		}
		mod5 = mod5 * smallBinom(md, id) % 5
		mm /= 5
		ii /= 5
	}
	if mod5%2 == mod2 {
		return mod5
	}
	return mod5 + 5
}

func hasSameDigits(s string) bool {
	digits := make([]int64, len(s))
	for i := 0; i < len(s); i++ {
		digits[i] = int64(s[i] - '0')
	}
	m := int64(len(digits)) - 2
	coeffs := make([]int64, m+1)
	for i := int64(0); i <= m; i++ {
		coeffs[i] = binomMod10(m, i)
	}
	var left, right int64
	for i := int64(0); i <= m; i++ {
		left += coeffs[i] * digits[i]
		right += coeffs[i] * digits[i+1]
	}
	return left%10 == right%10
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3461
	var check int64
	for c := 0; c < 2000; c++ {
		n := 800 + nextRandom(&seed)%801
		buf := make([]byte, n)
		for i := int64(0); i < n; i++ {
			buf[i] = byte('0' + nextRandom(&seed)%10)
		}
		got := int64(0)
		if hasSameDigits(string(buf)) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
