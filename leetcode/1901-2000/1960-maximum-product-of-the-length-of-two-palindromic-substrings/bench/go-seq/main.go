// LeetCode #1960 bench: ten strings of 10^5 letters built once, five
// from two letters and five from three, then 100 calls of the ★ arm, each
// on the string the checksum so far picks.

package main

import "fmt"

// Manacher's scan gives `reach[c]`, the odd palindromes centred at `c`;
// the longest ending and starting at each place spread from each centre's
// longest, then the best on each side of each cut multiplied
func maxProduct(s string) int64 {
	n := int64(len(s))
	reach := make([]int64, n)
	lo, hi := int64(0), int64(-1)
	for i := int64(0); i < n; i++ {
		k := int64(1)
		if i <= hi {
			k = min(reach[lo+hi-i], hi-i+1)
		}
		for i-k >= 0 && i+k < n && s[i-k] == s[i+k] {
			k++
		}
		reach[i] = k
		if i+k-1 > hi {
			lo = i - k + 1
			hi = i + k - 1
		}
	}
	ending := make([]int64, n)
	starting := make([]int64, n)
	for i := range ending {
		ending[i] = 1
		starting[i] = 1
	}
	for c := int64(0); c < n; c++ {
		e := c + reach[c] - 1
		ending[e] = max(ending[e], 2*reach[c]-1)
		st := c - reach[c] + 1
		starting[st] = max(starting[st], 2*reach[c]-1)
	}
	for i := n - 2; i >= 0; i-- {
		ending[i] = max(ending[i], ending[i+1]-2)
	}
	for i := int64(1); i < n; i++ {
		starting[i] = max(starting[i], starting[i-1]-2)
	}
	for i := int64(1); i < n; i++ {
		ending[i] = max(ending[i], ending[i-1])
	}
	for i := n - 2; i >= 0; i-- {
		starting[i] = max(starting[i], starting[i+1])
	}
	best := int64(0)
	for cut := int64(0); cut < n-1; cut++ {
		best = max(best, ending[cut]*starting[cut+1])
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1960)
	strs := make([]string, 0, 10)
	for k := int64(0); k < 10; k++ {
		b := make([]byte, 100000)
		for i := range b {
			b[i] = byte('a' + nextRandom(&seed)%(2+k%2))
		}
		strs = append(strs, string(b))
	}
	check := int64(0)
	for c := 0; c < 100; c++ {
		check = (check*31 + maxProduct(strs[check%10])) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
