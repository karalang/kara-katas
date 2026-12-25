// LeetCode #3556 bench -- Go: the star
// arm (enumerate substrings by growing
// the value, odd trial division, a map
// as the set of distinct primes, sum
// the three largest) on 10000 digit
// strings of length 10 generated in
// the loop from the LCG (seed 3556),
// each digit uniform in 0..9.
// Generation is inside the timed
// region. The checksum folds in every
// answer as check = (check * 131 + got
// % 1000000007 + 1) % 1000000007.

package main

import (
	"fmt"
	"sort"
)

func isPrimeTrial(x int64) bool {
	if x < 2 {
		return false
	}
	if x%2 == 0 {
		return x == 2
	}
	for d := int64(3); d*d <= x; d += 2 {
		if x%d == 0 {
			return false
		}
	}
	return true
}

func sumOfLargestPrimes(s string) int64 {
	primes := make(map[int64]bool)
	for i := 0; i < len(s); i++ {
		var value int64
		for j := i; j < len(s); j++ {
			value = value*10 + int64(s[j]-'0')
			if isPrimeTrial(value) {
				primes[value] = true
			}
		}
	}
	sorted := make([]int64, 0, len(primes))
	for p := range primes {
		sorted = append(sorted, p)
	}
	sort.Slice(sorted, func(a, b int) bool {
		return sorted[a] < sorted[b]
	})
	var total int64
	for k := 0; k < len(sorted) && k < 3; k++ {
		total += sorted[len(sorted)-1-k]
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3556
	var check int64
	for c := 0; c < 10000; c++ {
		bytes := make([]byte, 0, 10)
		for i := 0; i < 10; i++ {
			d := nextRandom(&seed) % 10
			bytes = append(bytes, byte('0'+d))
		}
		got := sumOfLargestPrimes(string(bytes))
		check = (check*131 + got%1000000007 + 1) %
			1000000007
	}
	fmt.Printf("10000 cases: checksum %d\n", check)
}
