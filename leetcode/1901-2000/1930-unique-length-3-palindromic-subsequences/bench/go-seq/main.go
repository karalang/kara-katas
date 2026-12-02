// LeetCode #1930: Unique Length-3 Palindromic Subsequences -- bench: the ★
// arm over 20 strings of 10^5 letters built once, 150 calls
package main

import "fmt"

func countPalindromicSubsequence(s string) int64 {
	var first, last [26]int64
	for c := range first {
		first[c] = -1
		last[c] = -1
	}
	for i := 0; i < len(s); i++ {
		c := s[i] - 'a'
		if first[c] == -1 {
			first[c] = int64(i)
		}
		last[c] = int64(i)
	}
	count := int64(0)
	for c := 0; c < 26; c++ {
		if first[c] != -1 && last[c]-first[c] >= 2 {
			middle := make([]bool, 26)
			for i := first[c] + 1; i < last[c]; i++ {
				middle[s[i]-'a'] = true
			}
			for _, m := range middle {
				if m {
					count++
				}
			}
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1930)
	texts := []string{}
	for k := 0; k < 20; k++ {
		b := make([]byte, 100000)
		for j := range b {
			b[j] = byte('a' + nextRandom(&seed)%26)
		}
		texts = append(texts, string(b))
	}
	check := int64(0)
	for i := int64(0); i < 150; i++ {
		got := countPalindromicSubsequence(texts[(check+i)%20])
		check = (check*31 + got + i) % 1000000007
	}
	fmt.Printf("150 calls: checksum %d\n", check)
}
