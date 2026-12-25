// Bench for LeetCode #3598: the star arm
// (prefix/suffix maxima of the adjacent
// LCPs plus the bridge pair) on 4000 cases
// generated in the loop. Each case draws
// from the LCG seeded 3598 -- state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536 -- first
// n uniform in 48..79, then a 24-letter
// base over 'a'..'d'; each word is a prefix
// of the base truncated to 8..23 letters
// plus a random suffix of 4..15 letters
// over 'a'..'d', so adjacent and bridge
// pairs share long prefixes and the LCP
// scans do real work. Generation is inside
// the timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + ans + 1)
// % 1000000007 and prints "4000 cases:
// checksum N".

package main

import "fmt"

func lcpLen(a string, b string) int64 {
	var k int64
	for k < int64(len(a)) && k < int64(len(b)) &&
		a[k] == b[k] {
		k++
	}
	return k
}

func longestCommonPrefix(words []string) []int64 {
	n := int64(len(words))
	ans := make([]int64, n)
	if n <= 1 {
		return ans
	}
	m := n - 1
	adj := make([]int64, m)
	for i := int64(0); i < m; i++ {
		adj[i] = lcpLen(words[i], words[i+1])
	}
	pref := make([]int64, m)
	var cur int64
	for i := int64(0); i < m; i++ {
		if adj[i] > cur {
			cur = adj[i]
		}
		pref[i] = cur
	}
	suff := make([]int64, m)
	cur = 0
	for i := m - 1; i >= 0; i-- {
		if adj[i] > cur {
			cur = adj[i]
		}
		suff[i] = cur
	}
	for i := int64(0); i < n; i++ {
		var best int64
		if i >= 2 && pref[i-2] > best {
			best = pref[i-2]
		}
		if i+1 < m && suff[i+1] > best {
			best = suff[i+1]
		}
		if i > 0 && i < n-1 {
			bridge := lcpLen(words[i-1], words[i+1])
			if bridge > best {
				best = bridge
			}
		}
		ans[i] = best
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3598
	var check int64
	for c := 0; c < 4000; c++ {
		n := 48 + nextRandom(&seed)%32
		base := make([]byte, 24)
		for j := range base {
			base[j] = byte(97 + nextRandom(&seed)%4)
		}
		words := make([]string, 0, n)
		for i := int64(0); i < n; i++ {
			plen := 8 + nextRandom(&seed)%16
			slen := 4 + nextRandom(&seed)%12
			w := make([]byte, 0, plen+slen)
			w = append(w, base[:plen]...)
			for j := int64(0); j < slen; j++ {
				w = append(w,
					byte(97+nextRandom(&seed)%4))
			}
			words = append(words, string(w))
		}
		for _, ans := range longestCommonPrefix(words) {
			check = (check*131 + ans + 1) % 1000000007
		}
	}
	fmt.Printf("4000 cases: checksum %d\n", check)
}
