// LeetCode #3503 bench -- Go: the star arm
// (palindrome bounds by centre expansion plus
// the match-run DP, combined at every boundary)
// on 10000 random string pairs of length 30
// (the constraint maximum) over a..d from the
// LCG (seed 3503). Generation is inside the
// timed region. The checksum folds in every
// answer.
package main

import "fmt"

// For each boundary, the longest palindromic
// substring starting there and the longest
// ending there (0 for the empty substring).
func palBounds(b []byte) ([]int64, []int64) {
	n := len(b)
	start := make([]int64, n+1)
	end := make([]int64, n+1)
	for center := 0; center < n; center++ {
		lo, hi := center, center
		for lo >= 0 && hi < n && b[lo] == b[hi] {
			length := int64(hi - lo + 1)
			if length > start[lo] {
				start[lo] = length
			}
			if length > end[hi+1] {
				end[hi+1] = length
			}
			lo--
			hi++
		}
		lo, hi = center-1, center
		for lo >= 0 && hi < n && b[lo] == b[hi] {
			length := int64(hi - lo + 1)
			if length > start[lo] {
				start[lo] = length
			}
			if length > end[hi+1] {
				end[hi+1] = length
			}
			lo--
			hi++
		}
	}
	return start, end
}

func longestPalindrome(s []byte, t []byte) int64 {
	n := len(s)
	m := len(t)
	sStart, _ := palBounds(s)
	_, tEnd := palBounds(t)
	// run[i][j]: how far s backwards from i
	// matches t forwards from j.
	run := make([][]int64, n)
	for i := range run {
		run[i] = make([]int64, m)
	}
	for i := 0; i < n; i++ {
		for j := 0; j < m; j++ {
			if s[i] == t[j] {
				v := int64(1)
				if i > 0 && j+1 < m {
					v += run[i-1][j+1]
				}
				run[i][j] = v
			}
		}
	}
	var ans int64
	for q := 0; q <= m; q++ {
		var bestA int64
		if q < m {
			for i := 0; i < n; i++ {
				if run[i][q] > bestA {
					bestA = run[i][q]
				}
			}
		}
		if tEnd[q]+2*bestA > ans {
			ans = tEnd[q] + 2*bestA
		}
	}
	for p := 0; p <= n; p++ {
		var bestB int64
		if p > 0 {
			for j := 0; j < m; j++ {
				if run[p-1][j] > bestB {
					bestB = run[p-1][j]
				}
			}
		}
		if sStart[p]+2*bestB > ans {
			ans = sStart[p] + 2*bestB
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3503
	var check int64
	for c := 0; c < 10000; c++ {
		s := make([]byte, 30)
		for i := range s {
			s[i] = byte('a' + nextRandom(&seed)%4)
		}
		t := make([]byte, 30)
		for i := range t {
			t[i] = byte('a' + nextRandom(&seed)%4)
		}
		check = (check*131 + longestPalindrome(s, t)) % 1000000007
	}
	fmt.Printf("10000 random cases: checksum %d\n", check)
}
