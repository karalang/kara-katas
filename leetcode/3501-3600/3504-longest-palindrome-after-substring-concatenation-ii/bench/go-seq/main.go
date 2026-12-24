// LeetCode #3504 bench -- Go: the star arm
// (Manacher start/end tables plus the two-row
// matching DP) on 150 random string pairs of
// length 300 over 'a'..'d' from the LCG (seed
// 3504: the 300 letters of s, then the 300 of
// t, per case). Generation is inside the timed
// region. The checksum folds in every answer.
package main

import "fmt"

// palStarts[p] = length of the longest
// palindrome in b starting at p (out[n] = 0),
// from Manacher's odd/even radii, bucketed by
// left edge and swept with a running maximum.
func palStarts(b []byte) []int64 {
	n := int64(len(b))
	d1 := make([]int64, n)
	l, r := int64(0), int64(-1)
	for i := int64(0); i < n; i++ {
		k := int64(1)
		if i <= r {
			k = d1[l+r-i]
			if r-i+1 < k {
				k = r - i + 1
			}
		}
		for i-k >= 0 && i+k < n && b[i-k] == b[i+k] {
			k++
		}
		d1[i] = k
		if i+k-1 > r {
			l = i - k + 1
			r = i + k - 1
		}
	}
	d2 := make([]int64, n)
	l, r = 0, -1
	for i := int64(0); i < n; i++ {
		k := int64(0)
		if i <= r {
			k = d2[l+r-i+1]
			if r-i+1 < k {
				k = r - i + 1
			}
		}
		for i-k-1 >= 0 && i+k < n && b[i-k-1] == b[i+k] {
			k++
		}
		d2[i] = k
		if i+k-1 > r {
			l = i - k
			r = i + k - 1
		}
	}
	oddAt := make([]int64, n)
	evenAt := make([]int64, n)
	for i := range oddAt {
		oddAt[i] = -1
		evenAt[i] = -1
	}
	for c := int64(0); c < n; c++ {
		lo := c - d1[c] + 1
		if c > oddAt[lo] {
			oddAt[lo] = c
		}
		le := c - d2[c]
		if c > evenAt[le] {
			evenAt[le] = c
		}
	}
	starts := make([]int64, n+1)
	mo, me := int64(-1), int64(-1)
	for p := int64(0); p < n; p++ {
		if oddAt[p] > mo {
			mo = oddAt[p]
		}
		if evenAt[p] > me {
			me = evenAt[p]
		}
		odd := 2*(mo-p) + 1
		even := int64(0)
		if me > p {
			even = 2 * (me - p)
		}
		if odd > even {
			starts[p] = odd
		} else {
			starts[p] = even
		}
	}
	return starts
}

func longestPalindrome(sb, tb []byte) int64 {
	n := int64(len(sb))
	m := int64(len(tb))
	starts := palStarts(sb)
	revT := make([]byte, m)
	for i := int64(0); i < m; i++ {
		revT[i] = tb[m-1-i]
	}
	revStarts := palStarts(revT)
	ends := make([]int64, m+1)
	for j := int64(0); j <= m; j++ {
		ends[j] = revStarts[m-j]
	}
	var best int64
	prev := make([]int64, m+1)
	for i := n; i >= 0; i-- {
		cur := make([]int64, m+1)
		for j := int64(0); j <= m; j++ {
			var k int64
			if i < n && j > 0 && sb[i] == tb[j-1] {
				k = prev[j-1] + 1
			}
			cur[j] = k
			middle := starts[i+k]
			if ends[j-k] > middle {
				middle = ends[j-k]
			}
			if 2*k+middle > best {
				best = 2*k + middle
			}
		}
		prev = cur
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3504
	var check int64
	for c := 0; c < 150; c++ {
		s := make([]byte, 300)
		for i := range s {
			s[i] = byte('a' + nextRandom(&seed)%4)
		}
		t := make([]byte, 300)
		for i := range t {
			t[i] = byte('a' + nextRandom(&seed)%4)
		}
		check = (check*131 + longestPalindrome(s, t)) % 1000000007
	}
	fmt.Printf("150 random cases: checksum %d\n", check)
}
