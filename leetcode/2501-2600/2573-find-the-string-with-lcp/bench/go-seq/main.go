// LeetCode #2573 bench -- Go: the star arm (greedy
// assignment by positive entries, verified by recomputing
// the LCP matrix) on 40 random cases from the LCG: a
// string of length 128..512 over 4 letters, its LCP
// matrix built inside the timed region, then solved.
// 4926905 matrix entries in all.
package main

import "fmt"

func verifyCodes(codes []int64, lcp [][]int64) bool {
	n := len(lcp)
	nextRow := make([]int64, n+1)
	curRow := make([]int64, n+1)
	for i := n - 1; i >= 0; i-- {
		for j := n - 1; j >= 0; j-- {
			if codes[i] == codes[j] {
				curRow[j] = 1 + nextRow[j+1]
			} else {
				curRow[j] = 0
			}
			if curRow[j] != lcp[i][j] {
				return false
			}
		}
		nextRow, curRow = curRow, nextRow
	}
	return true
}

func findTheString(lcp [][]int64) string {
	n := len(lcp)
	if n == 0 {
		return ""
	}
	for _, row := range lcp {
		if len(row) != n {
			return ""
		}
	}
	codes := make([]int64, n)
	for i := range codes {
		codes[i] = -1
	}
	var nextLetter int64
	for i := 0; i < n; i++ {
		if codes[i] < 0 {
			if nextLetter >= 26 {
				return ""
			}
			codes[i] = nextLetter
			nextLetter++
		}
		for j := i + 1; j < n; j++ {
			if lcp[i][j] > 0 {
				if codes[j] >= 0 && codes[j] != codes[i] {
					return ""
				}
				codes[j] = codes[i]
			}
		}
	}
	if !verifyCodes(codes, lcp) {
		return ""
	}
	out := make([]byte, n)
	for i, code := range codes {
		out[i] = byte('a' + code)
	}
	return string(out)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func foldAnswer(check int64, s string) int64 {
	h := (check*131 + int64(len(s)) + 1) % 1000000007
	for i := 0; i < len(s); i++ {
		h = (h*131 + int64(s[i]-'a') + 1) % 1000000007
	}
	return h
}

func lcpMatrix(codes []int64) [][]int64 {
	n := len(codes)
	m := make([][]int64, n)
	for i := range m {
		m[i] = make([]int64, n)
	}
	for i := n - 1; i >= 0; i-- {
		for j := n - 1; j >= 0; j-- {
			if codes[i] == codes[j] {
				var diag int64
				if i+1 < n && j+1 < n {
					diag = m[i+1][j+1]
				}
				m[i][j] = diag + 1
			}
		}
	}
	return m
}

func main() {
	var seed int64 = 2573
	var check int64
	for c := 0; c < 40; c++ {
		n := 128 + nextRandom(&seed)%385
		codes := make([]int64, 0, n)
		for i := int64(0); i < n; i++ {
			codes = append(codes, nextRandom(&seed)%4)
		}
		got := findTheString(lcpMatrix(codes))
		check = foldAnswer(check, got)
	}
	fmt.Printf("40 random cases: checksum %d\n", check)
}
