// LeetCode #3518 bench -- Go: the star arm
// (left-to-right rank walk over the half
// multiset, distinct-permutation counts
// capped at k + 1) on one length-10000
// palindrome -- 5000 half letters in a..z
// from the LCG (seed 3518), mirrored --
// queried 300 times with k in 1..=1000000
// drawn from the same LCG stream.
// Generation is inside the timed region;
// the 300 queries dominate it. The
// checksum folds in the last 64 bytes of
// each answer's first half, where the
// rank actually changes the answer (the
// prefix is the sorted half until the
// remaining permutations drop below k).
package main

import "fmt"

func countPermutations(half *[26]int64, rem int64,
	cap int64) int64 {
	var ways int64 = 1
	left := rem
	for c := 0; c < 26; c++ {
		cnt := half[c]
		if cnt > 0 {
			take := cnt
			if left-cnt < take {
				take = left - cnt
			}
			var comb int64 = 1
			for step := int64(1); step <= take; step++ {
				comb = comb * (left - step + 1) / step
				if comb >= cap {
					return cap
				}
			}
			ways = ways * comb
			if ways >= cap {
				return cap
			}
			left -= cnt
		}
	}
	return ways
}

func smallestPalindrome(s []byte, k int64) []byte {
	if k < 1 {
		return nil
	}
	var freq [26]int64
	for _, ch := range s {
		freq[ch-'a']++
	}
	var half [26]int64
	var halfLen int64
	var mid int64 = -1
	var odd int64
	for c := 0; c < 26; c++ {
		half[c] = freq[c] / 2
		halfLen += half[c]
		if freq[c]%2 == 1 {
			odd++
			mid = int64(c)
		}
	}
	if odd > 1 {
		return nil
	}
	cap := k + 1
	if countPermutations(&half, halfLen, cap) < k {
		return nil
	}
	rank := k
	rem := halfLen
	var chosen []int64
	for pos := int64(0); pos < halfLen; pos++ {
		for c := 0; c < 26; c++ {
			if half[c] > 0 {
				half[c]--
				ways := countPermutations(
					&half, rem-1, cap)
				if ways >= rank {
					chosen = append(chosen, int64(c))
					break
				}
				rank -= ways
				half[c]++
			}
		}
		rem--
	}
	var out []byte
	for _, c := range chosen {
		out = append(out, byte('a'+c))
	}
	if mid >= 0 {
		out = append(out, byte('a'+mid))
	}
	for i := len(chosen) - 1; i >= 0; i-- {
		out = append(out, byte('a'+chosen[i]))
	}
	return out
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3518
	half := make([]int64, 5000)
	for i := range half {
		half[i] = nextRandom(&seed) % 26
	}
	s := make([]byte, 10000)
	for i, c := range half {
		s[i] = byte('a' + c)
		s[9999-i] = s[i]
	}
	var check int64
	for q := 0; q < 300; q++ {
		k := 1 + nextRandom(&seed)%1000000
		ans := smallestPalindrome(s, k)
		if len(ans) == 0 {
			check = (check * 131) % 1000000007
		} else {
			for j := 4936; j < 5000; j++ {
				check = (check*131 +
					int64(ans[j])) % 1000000007
			}
		}
	}
	fmt.Printf("300 queries: checksum %d\n", check)
}
