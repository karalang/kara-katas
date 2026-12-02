// LeetCode #2954: Count the Number of Infection Sequences -- Go mirror
// of infect.kara (★): (healthy)! over each gap's size!, times
// 2^(size - 1) for each gap with sick on both sides, factorials tabled
// once.
package main

import "fmt"

const P = 1000000007

func power(base, exp int64) int64 {
	result, b, e := int64(1), base%P, exp
	for e > 0 {
		if e%2 == 1 {
			result = result * b % P
		}
		b = b * b % P
		e /= 2
	}
	return result
}

func numberOfSequence(n int64, sick []int64) int64 {
	fact := make([]int64, n+1)
	invFact := make([]int64, n+1)
	fact[0] = 1
	for i := int64(1); i <= n; i++ {
		fact[i] = fact[i-1] * i % P
	}
	invFact[n] = power(fact[n], P-2)
	for i := n; i >= 1; i-- {
		invFact[i-1] = invFact[i] * i % P
	}
	m := int64(len(sick))
	ways := fact[n-m]
	ways = ways * invFact[sick[0]] % P
	ways = ways * invFact[n-1-sick[m-1]] % P
	for t := int64(1); t < m; t++ {
		gap := sick[t] - sick[t-1] - 1
		if gap > 0 {
			ways = ways * invFact[gap] % P * power(2, gap-1) % P
		}
	}
	return ways
}

var seed int64 = 2954

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds, n = 50, 2, 100000
	cases := make([][]int64, count)
	for c := range cases {
		for i := int64(0); i < n; i++ {
			if nextRandom()%50 == 0 {
				cases[c] = append(cases[c], i)
			}
		}
		if len(cases[c]) == 0 {
			cases[c] = append(cases[c], 0)
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, sick := range cases {
			check = (check*31 + numberOfSequence(n, sick) + round) % 1000000007
		}
	}
	fmt.Printf("%d rows of %d children, %d rounds: checksum %d\n", count, n, rounds, check)
}
