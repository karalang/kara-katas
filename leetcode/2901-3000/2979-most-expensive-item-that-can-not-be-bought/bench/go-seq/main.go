// LeetCode #2979: Most Expensive Item That Can Not Be Bought -- the bench
// twin of item.kara: Sylvester's p * q - p - q, each call's pair chosen
// by the checksum so far.
package main

import "fmt"

func mostExpensiveItem(primeOne, primeTwo int64) int64 {
	return primeOne*primeTwo - primeOne - primeTwo
}

func main() {
	calls := 10000000
	composite := make([]bool, 10000)
	primes := []int64{}
	for p := 2; p < 10000; p++ {
		if !composite[p] {
			primes = append(primes, int64(p))
			for m := p * p; m < 10000; m += p {
				composite[m] = true
			}
		}
	}
	type pair struct{ a, b int64 }
	pairs := []pair{}
	for _, a := range primes {
		for _, b := range primes {
			if a != b && a*b < 100000 {
				pairs = append(pairs, pair{a, b})
			}
		}
	}
	check := int64(0)
	for i := 0; i < calls; i++ {
		p := pairs[check%int64(len(pairs))]
		check = (check*31 + mostExpensiveItem(p.a, p.b)) % 1000000007
	}
	fmt.Printf("%d calls over %d pairs: checksum %d\n", calls, len(pairs), check)
}
