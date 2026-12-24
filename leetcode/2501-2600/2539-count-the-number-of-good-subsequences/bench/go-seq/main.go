// LeetCode #2539 bench -- Go: the star arm (count by letter
// frequency, factorials and inverse factorials) on 200
// random cases from the LCG: 1..10000 letters each (the
// constraint maximum), drawn from the first 1..4 letters
// so frequencies run into the thousands and the factorial
// tables and k sweep are exercised.
package main

import "fmt"

const mod = 1000000007

func powmod(base, exp int64) int64 {
	b := base % mod
	e := exp
	result := int64(1)
	for e > 0 {
		if e%2 == 1 {
			result = result * b % mod
		}
		b = b * b % mod
		e /= 2
	}
	return result
}

func countGoodSubsequences(s []byte) int64 {
	var counts [26]int64
	for _, b := range s {
		counts[b-'a']++
	}
	var maxFreq int64
	for _, cnt := range counts {
		if cnt > maxFreq {
			maxFreq = cnt
		}
	}
	if maxFreq == 0 {
		return 0
	}
	fact := make([]int64, maxFreq+1)
	fact[0] = 1
	for i := int64(1); i < maxFreq+1; i++ {
		fact[i] = fact[i-1] * i % mod
	}
	invFact := make([]int64, maxFreq+1)
	invFact[maxFreq] = powmod(fact[maxFreq], mod-2)
	for i := maxFreq; i > 0; i-- {
		invFact[i-1] = invFact[i] * i % mod
	}
	var ans int64
	for k := int64(1); k < maxFreq+1; k++ {
		prod := int64(1)
		for _, cnt := range counts {
			if cnt >= k {
				comb := fact[cnt] * invFact[k] % mod * invFact[cnt-k] % mod
				prod = prod * (1 + comb) % mod
			}
		}
		ans = (ans + prod - 1 + mod) % mod
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2539
	var check int64
	for c := 0; c < 200; c++ {
		n := 1 + nextRandom(&seed)%10000
		letters := 1 + nextRandom(&seed)%4
		var s []byte
		for i := int64(0); i < n; i++ {
			s = append(s, byte('a'+nextRandom(&seed)%letters))
		}
		got := countGoodSubsequences(s)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
